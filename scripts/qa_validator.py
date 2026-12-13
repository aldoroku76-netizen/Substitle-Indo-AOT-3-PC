#!/usr/bin/env python3
"""
Automated QA Validator for Attack on Titan 3 Indonesian Localization.
Validates translated JSON files against:
  1. Tag & Control Code Integrity ({{...}}, non-pronoun <...>, control codes, newlines)
  2. DNT Anti-Leak Check (dnt_glossary.json)
  3. Term Mapping Opsi B Consistency (term_mapping.json)
  4. UI Length Guardrail (WARN if GUI string < 30 chars exceeds 150% EN length)
  5. Untranslated / Encoding / JSON-Markdown Artifact Leak Check
"""

import argparse
import json
import pathlib
import re
import sys
from collections import Counter

WS_DIR = pathlib.Path(__file__).resolve().parent.parent
TRANSLATED_DIR = WS_DIR / "work" / "translated_id"
DNT_PATH = WS_DIR / "dnt_glossary.json"
TERM_PATH = WS_DIR / "term_mapping.json"
QA_REPORT_PATH = WS_DIR / "work" / "qa_report.json"

RE_CURLY_TAG = re.compile(r"\{\{[^{}]+\}\}")
RE_ANGLE_TAG = re.compile(r"</?[a-zA-Z_][a-zA-Z0-9_:= -]*>")
RE_CTRL_CHAR = re.compile(r"[\x00-\x1f]")

RE_ARTIFACT_LEAK = re.compile(
    r"(```|\*\*[^*]+\*\*|\"translated_id\"\s*:|\"original_en\"\s*:|^\s*(?:Terjemahan|Translation|Output)\s*:)",
    re.MULTILINE,
)

PLURAL_ACCEPT_SINGULAR = {
    "Titans": "Titan",
    "Abnormals": "Abnormal",
    "Regular Titans": "Regular Titan",
    "Abnormal Titans": "Abnormal Titan",
    "Armored Titans": "Armored Titan",
    "Colossus Titans": "Colossus Titan",
    "Wall Titans": "Wall Titan",
    "Mindless Titans": "Mindless Titan",
    "Pure Titans": "Pure Titan",
    "Thunder Spears": "Thunder Spear",
    "Yeagerists": "Yeagerist",
}

ALLOW_IDENTICAL_EXACT = {
    "OK", "ID", "PC", "HDR", "SDR", "FPS", "Hz", "V-Sync", "DLSS", "FSR", "XeSS",
    "NVIDIA DLSS", "AMD FSR", "Intel XeSS", "DirectX 12", "Windows", "Steam",
    "English", "Deutsch", "Français", "Italiano", "Español (España)",
    "日本語", "한국어", "中文 (简体)", "中文 (繁體)", "RGB", "SFX", "BGM", "UI", "HUD",
    "FOV", "MSAA", "FXAA", "TAA", "SSAO", "HBAO", "VME", "ODM", "DLC", "Copyright",
}


def load_rules():
    dnt_raw = json.loads(DNT_PATH.read_text(encoding="utf-8"))
    term_raw = json.loads(TERM_PATH.read_text(encoding="utf-8"))
    dnt_entries = []
    for cat_name, cat_obj in dnt_raw["categories"].items():
        strict_case = bool(cat_obj.get("strict_case", True))
        for term in cat_obj["entries"]:
            flags = 0 if strict_case else re.IGNORECASE
            pat = re.compile(rf"\b{re.escape(term)}\b", flags)
            dnt_entries.append((cat_name, term, strict_case, pat))
    dnt_entries.sort(key=lambda x: -len(x[1]))

    term_rules = []
    for tm in term_raw["term_mappings"]:
        src_pats = [re.compile(rf"\b{re.escape(s)}\b", re.IGNORECASE) for s in tm["source_en"]]
        targets = [tm["target_id"].lower()]
        if tm.get("short_form_id"):
            targets.append(tm["short_form_id"].lower())
        term_rules.append((tm["source_en"], src_pats, targets))
    return dnt_entries, term_rules


def extract_non_pronoun_angles(text: str) -> Counter:
    tags = [
        t for t in RE_ANGLE_TAG.findall(text)
        if t.lower() not in ("<pronoun>", "</pronoun>")
    ]
    return Counter(tags)


def validate_file(json_path: pathlib.Path, dnt_entries=None, term_rules=None) -> tuple[list[dict], list[dict]]:
    if dnt_entries is None or term_rules is None:
        dnt_entries, term_rules = load_rules()

    doc = json.loads(json_path.read_text(encoding="utf-8"))
    cat = doc.get("category", "")
    vpath = doc.get("file_path", json_path.name)
    errors = []
    warnings = []

    for e in doc.get("entries", []):
        en = e.get("original_en", "")
        tr = e.get("translated_id", "")
        sid = e.get("string_id_hex", f"idx:{e.get('index')}")

        if not en.strip():
            if tr.strip():
                errors.append({
                    "rule": "NON_EMPTY_ON_EMPTY_SLOT",
                    "file": vpath,
                    "string_id": sid,
                    "detail": f"Empty original_en slot has non-empty translated_id={tr!r}",
                })
            continue

        if not tr.strip():
            errors.append({
                "rule": "EMPTY_TRANSLATION",
                "file": vpath,
                "string_id": sid,
                "detail": f"Missing translated_id for EN={en[:80]!r}",
            })
            continue

        try:
            tr.encode("utf-8")
        except UnicodeEncodeError as ex:
            errors.append({
                "rule": "INVALID_UTF8",
                "file": vpath,
                "string_id": sid,
                "detail": str(ex),
            })
        if "\ufffd" in tr:
            errors.append({
                "rule": "REPLACEMENT_CHAR",
                "file": vpath,
                "string_id": sid,
                "detail": f"Contains U+FFFD in {tr[:80]!r}",
            })
        if RE_ARTIFACT_LEAK.search(tr):
            errors.append({
                "rule": "ARTIFACT_LEAK",
                "file": vpath,
                "string_id": sid,
                "detail": f"Possible markdown/JSON/prompt artifact leaked in {tr[:90]!r}",
            })

        en_curly = Counter(RE_CURLY_TAG.findall(en))
        tr_curly = Counter(RE_CURLY_TAG.findall(tr))
        if en_curly != tr_curly:
            errors.append({
                "rule": "CURLY_TAG_MISMATCH",
                "file": vpath,
                "string_id": sid,
                "detail": f"EN tags {dict(en_curly)} != ID tags {dict(tr_curly)}",
            })

        en_angles = extract_non_pronoun_angles(en)
        tr_angles = extract_non_pronoun_angles(tr)
        if en_angles != tr_angles:
            errors.append({
                "rule": "ANGLE_TAG_MISMATCH",
                "file": vpath,
                "string_id": sid,
                "detail": f"EN angles {dict(en_angles)} != ID angles {dict(tr_angles)}",
            })

        en_ctrl = Counter(RE_CTRL_CHAR.findall(en))
        tr_ctrl = Counter(RE_CTRL_CHAR.findall(tr))
        if en_ctrl != tr_ctrl:
            errors.append({
                "rule": "CONTROL_OR_NEWLINE_MISMATCH",
                "file": vpath,
                "string_id": sid,
                "detail": f"EN ctrl/newlines { {repr(k): v for k, v in en_ctrl.items()} } != ID { {repr(k): v for k, v in tr_ctrl.items()} }",
            })

        for cat_name, term, strict_case, pat in dnt_entries:
            if pat.search(en):
                ok = bool(pat.search(tr))
                if not ok and term in PLURAL_ACCEPT_SINGULAR:
                    stem = PLURAL_ACCEPT_SINGULAR[term]
                    flags = 0 if strict_case else re.IGNORECASE
                    if re.search(rf"\b{re.escape(stem)}\b", tr, flags):
                        ok = True
                if not ok:
                    errors.append({
                        "rule": "DNT_VIOLATION",
                        "file": vpath,
                        "string_id": sid,
                        "detail": f"DNT term {term!r} ({cat_name}) missing/altered in ID={tr[:90]!r} (EN={en[:90]!r})",
                    })

        tr_low = tr.lower()
        for src_names, src_pats, expected_targets in term_rules:
            if any(p.search(en) for p in src_pats):
                if not any(tgt in tr_low for tgt in expected_targets):
                    errors.append({
                        "rule": "TERM_MAPPING_MISMATCH",
                        "file": vpath,
                        "string_id": sid,
                        "detail": f"EN has {src_names} -> ID must include one of {expected_targets}. Got ID={tr[:90]!r}",
                    })

        if cat == "GUI" and 0 < len(en) < 30:
            if len(tr) > len(en) * 1.5:
                warnings.append({
                    "rule": "UI_LENGTH_OVER_150PCT",
                    "file": vpath,
                    "string_id": sid,
                    "detail": f"EN({len(en)})={en!r} -> ID({len(tr)}, {len(tr)*100//len(en)}%)={tr!r}",
                })

        if en == tr and len(en) >= 18 and en not in ALLOW_IDENTICAL_EXACT:
            stripped = RE_CURLY_TAG.sub("", en).strip()
            if len(stripped.split()) >= 3 and not any(k in en for k in ("©", "Copyright", "All rights reserved", "Inc.", "Ltd.", "Corporation", "DirectX", "NVIDIA", "AMD", "Intel", "Steam", "Dolby", "Criware", "Bink", "Oodle", "FidelityFX", "XeSS")):
                warnings.append({
                    "rule": "POSSIBLE_UNTRANSLATED",
                    "file": vpath,
                    "string_id": sid,
                    "detail": f"ID identical to EN: {en[:90]!r}",
                })

    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description="Validate translated A.O.T. 3 JSON files.")
    parser.add_argument("paths", nargs="*", help="Specific JSON files or dirs")
    args = parser.parse_args()

    targets = []
    if args.paths:
        for p_str in args.paths:
            p = pathlib.Path(p_str)
            if p.is_dir():
                targets.extend(sorted(p.rglob("*.json")))
            elif p.is_file():
                targets.append(p)
    else:
        targets = sorted(TRANSLATED_DIR.rglob("*.json"))

    targets = [t for t in targets if t.name != "_manifest.json"]
    if not targets:
        print("[INFO] No translated JSON files found to validate.")
        sys.exit(0)

    dnt_entries, term_rules = load_rules()
    all_errors = []
    all_warnings = []
    for jf in targets:
        errs, warns = validate_file(jf, dnt_entries, term_rules)
        all_errors.extend(errs)
        all_warnings.extend(warns)

    print(f"=== QA VALIDATOR SUMMARY ({len(targets)} files) ===")
    print(f"Errors   : {len(all_errors)}")
    print(f"Warnings : {len(all_warnings)}")
    if all_errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
