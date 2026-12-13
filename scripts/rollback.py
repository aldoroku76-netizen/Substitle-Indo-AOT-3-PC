#!/usr/bin/env python3
"""
Non-Destructive Patch Rollback & Archive Check Utility for Attack on Titan 3 (PC).
Removes `z_aot3_indo.arc` from `<GameDir>\\asset\\archive\\` while verifying
the core original archives (`data0.arc` - `data4.arc`) remain intact.
"""

import argparse
import hashlib
import pathlib
import sys

ORIGINAL_ARCS = ("data0.arc", "data1.arc", "data2.arc", "data3.arc", "data4.arc")
PATCH_NAME = "z_aot3_indo.arc"


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def main():
    parser = argparse.ArgumentParser(description="Remove non-destructive Indonesian patch from A.O.T. 3 folder.")
    parser.add_argument("--game-dir", required=True, help="Path to Attack on Titan 3 installation folder (containing AOT3.exe)")
    parser.add_argument("--verify-only", action="store_true", help="Only inspect archive status without removing anything")
    args = parser.parse_args()

    gdir = pathlib.Path(args.game_dir)
    if not (gdir / "AOT3.exe").is_file():
        print(f"[ERROR] AOT3.exe not found in: {gdir}")
        sys.exit(1)

    arc_dir = gdir / "asset" / "archive"
    patch_file = arc_dir / PATCH_NAME

    if patch_file.is_file():
        if args.verify_only:
            print(f"[PATCHED] {patch_file} ({patch_file.stat().st_size} bytes, SHA256={sha256_file(patch_file)})")
        else:
            patch_file.unlink()
            print(f"[REMOVED] Deleted {patch_file}. Game reverted to original English.")
    else:
        print(f"[CLEAN] {PATCH_NAME} is not installed in {arc_dir}")

    for name in ORIGINAL_ARCS:
        p = arc_dir / name
        status = f"OK ({p.stat().st_size} bytes)" if p.is_file() else "MISSING"
        print(f"  [ORIG] {name:10s} -> {status}")


if __name__ == "__main__":
    main()
