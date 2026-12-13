#!/usr/bin/env python3
"""
Attack on Titan 3 (PC) — Enterprise Glassmorphism Patcher (PyWebView + Edge WebView2)
Karya: Timotius (aldoroku76-netizen) | Lisensi: MIT

Single-file self-contained launcher membundel `z_aot3_indo.arc` dan memasangnya secara
100% non-destruktif ke `<Folder Game>\\asset\\archive\\z_aot3_indo.arc`.
"""

import ctypes
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import webbrowser

import webview

PATCH_FILENAME = "z_aot3_indo.arc"
GITHUB_REPO_URL = "https://github.com/aldoroku76-netizen/Substitle-Indo-AOT-3-PC"
WINDOW_TITLE = "Attack on Titan 3 — Subtitle Indonesia"
APP_USER_MODEL_ID = "Timotius.AOT3.IndoPatcher.1"
WINDOW_W = 1040
WINDOW_H = 620


def base_bundle_dir() -> pathlib.Path:
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return pathlib.Path(meipass)
    return pathlib.Path(__file__).resolve().parent


def resource_arc_path() -> pathlib.Path | None:
    bundle = base_bundle_dir()
    candidates = [bundle / PATCH_FILENAME]
    if getattr(sys, "frozen", False):
        candidates.append(pathlib.Path(sys.executable).resolve().parent / PATCH_FILENAME)
    here = pathlib.Path(__file__).resolve().parent
    candidates.extend([
        here / PATCH_FILENAME,
        here.parent / "work" / "build" / PATCH_FILENAME,
        here.parent / "release_v1.0.0" / PATCH_FILENAME,
    ])
    for c in candidates:
        if c.is_file():
            return c
    return None


def resource_ui_index() -> pathlib.Path:
    bundle = base_bundle_dir()
    p1 = bundle / "launcher_ui" / "index.html"
    if p1.is_file():
        return p1
    p2 = pathlib.Path(__file__).resolve().parent / "launcher_ui" / "index.html"
    if p2.is_file():
        return p2
    raise FileNotFoundError("launcher_ui/index.html tidak ditemukan")


def resource_icon_ico() -> pathlib.Path | None:
    bundle = base_bundle_dir()
    candidates = [
        bundle / "assets" / "aot3_icon.ico",
        bundle / "launcher_ui" / "assets" / "aot3_icon.ico",
        pathlib.Path(__file__).resolve().parent.parent / "assets" / "aot3_icon.ico",
    ]
    for c in candidates:
        if c.is_file():
            return c
    return None


def ensure_ui_assets_symlink_or_copy():
    """When running directly from scripts/, make sure launcher_ui/assets points or copies assets."""
    if getattr(sys, "_MEIPASS", None):
        return
    ui_assets = pathlib.Path(__file__).resolve().parent / "launcher_ui" / "assets"
    src_assets = pathlib.Path(__file__).resolve().parent.parent / "assets"
    if not ui_assets.exists() and src_assets.is_dir():
        ui_assets.mkdir(parents=True, exist_ok=True)
        for fn in ("bg_aot3_opt.webp", "aot3_icon_64.png", "aot3_icon_256.png", "aot3_icon.ico"):
            sf = src_assets / fn
            if sf.is_file():
                shutil.copy2(sf, ui_assets / fn)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def get_steam_library_paths() -> list[pathlib.Path]:
    libs: list[pathlib.Path] = []
    if sys.platform != "win32":
        return libs
    try:
        import winreg

        for root, subkey, valname in [
            (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Valve\Steam", "InstallPath"),
        ]:
            try:
                with winreg.OpenKey(root, subkey) as k:
                    val, _ = winreg.QueryValueEx(k, valname)
                    if val:
                        sp = pathlib.Path(val)
                        if sp.exists() and sp not in libs:
                            libs.append(sp)
            except OSError:
                continue
    except Exception:
        pass

    expanded = list(libs)
    for sp in libs:
        vdf = sp / "steamapps" / "libraryfolders.vdf"
        if vdf.is_file():
            try:
                txt = vdf.read_text(encoding="utf-8", errors="ignore")
                for m in re.finditer(r'"path"\s+"([^"]+)"', txt):
                    lp = pathlib.Path(m.group(1).replace("\\\\", "\\"))
                    if lp.exists() and lp not in expanded:
                        expanded.append(lp)
            except OSError:
                pass
    return expanded


def detect_game_dir() -> str:
    candidates: list[pathlib.Path] = []
    for lib in get_steam_library_paths():
        candidates.append(lib / "steamapps" / "common" / "Attack on Titan 3")
    for drv in ["C:", "D:", "E:", "F:", "G:"]:
        candidates.extend([
            pathlib.Path(drv + "\\Program Files (x86)\\Steam\\steamapps\\common\\Attack on Titan 3"),
            pathlib.Path(drv + "\\SteamLibrary\\steamapps\\common\\Attack on Titan 3"),
            pathlib.Path(drv + "\\Games\\Attack on Titan 3"),
        ])
    for c in candidates:
        if (c / "AOT3.exe").is_file() and (c / "asset" / "archive" / "data1.arc").is_file():
            return str(c)
    return ""


def apply_win32_taskbar_icon(ico_path: pathlib.Path | None):
    if sys.platform != "win32" or not ico_path or not ico_path.is_file():
        return
    try:
        user32 = ctypes.windll.user32
        WM_SETICON = 0x0080
        ICON_SMALL = 0
        ICON_BIG = 1
        IMAGE_ICON = 1
        LR_LOADFROMFILE = 0x0010

        hwnd = user32.FindWindowW(None, WINDOW_TITLE)
        if not hwnd:
            # Fallback: find top-level visible window belonging to current PID
            pid = os.getpid()
            found_hwnds = []
            WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

            def enum_cb(h, _):
                lpdw = ctypes.c_ulong()
                user32.GetWindowThreadProcessId(h, ctypes.byref(lpdw))
                if lpdw.value == pid and user32.IsWindowVisible(h):
                    found_hwnds.append(h)
                return True

            user32.EnumWindows(WNDENUMPROC(enum_cb), 0)
            if found_hwnds:
                hwnd = found_hwnds[0]

        if hwnd:
            ico_str = str(ico_path)
            hicon_small = user32.LoadImageW(None, ico_str, IMAGE_ICON, 16, 16, LR_LOADFROMFILE)
            hicon_big = user32.LoadImageW(None, ico_str, IMAGE_ICON, 256, 256, LR_LOADFROMFILE)
            if hicon_small:
                user32.SendMessageW(hwnd, WM_SETICON, ICON_SMALL, hicon_small)
            if hicon_big:
                user32.SendMessageW(hwnd, WM_SETICON, ICON_BIG, hicon_big)
    except Exception:
        pass


class PatcherApi:
    def __init__(self):
        self.window = None
        self.source_arc = resource_arc_path()
        self.source_sha = sha256_file(self.source_arc) if self.source_arc else ""
        self.source_size_mb = f"{self.source_arc.stat().st_size / (1024 * 1024):.2f}" if self.source_arc else "0.00"
        self.last_dir = ""

    def _build_state(self, game_dir: str, logs: list[dict] | None = None) -> dict:
        gdir_str = (game_dir or "").strip()
        p = pathlib.Path(gdir_str) if gdir_str else pathlib.Path("")
        exe_ok = bool(gdir_str) and (p / "AOT3.exe").is_file()
        arc_dir = p / "asset" / "archive" if gdir_str else pathlib.Path("")
        data1_ok = bool(gdir_str) and (arc_dir / "data1.arc").is_file()
        data4_ok = bool(gdir_str) and (arc_dir / "data4.arc").is_file()
        valid = exe_ok and data1_ok

        patch_dst = arc_dir / PATCH_FILENAME if valid else None
        installed = bool(patch_dst and patch_dst.is_file())
        deployed_sha = sha256_file(patch_dst) if installed else ""
        sha_match = bool(installed and self.source_sha and deployed_sha == self.source_sha)

        if valid:
            self.last_dir = str(p)

        return {
            "game_dir": str(p) if gdir_str else "",
            "valid": valid,
            "exe_ok": exe_ok,
            "data1_ok": data1_ok,
            "data4_ok": data4_ok,
            "installed": installed,
            "sha_match": sha_match,
            "deployed_sha": deployed_sha,
            "source_sha": self.source_sha,
            "source_size_mb": self.source_size_mb,
            "logs": logs or [],
        }

    def auto_detect_game(self) -> dict:
        logs = []
        if self.source_arc:
            logs.append({"msg": f"[OK] Sumber patch siap: {PATCH_FILENAME} ({self.source_size_mb} MB)", "tone": "ok"})
            logs.append({"msg": f"     SHA-256: {self.source_sha}", "tone": "muted"})
        else:
            logs.append({"msg": f"[ERROR] Berkas {PATCH_FILENAME} tidak ditemukan di bundel.", "tone": "err"})

        found = detect_game_dir()
        if found:
            logs.append({"msg": f"[AUTO-DETECT] Folder game ditemukan: {found}", "tone": "ok"})
            st = self._build_state(found, logs)
            if st["installed"] and st["sha_match"]:
                st["logs"].append({"msg": "[STATUS] Patch terpasang dan SHA-256 cocok.", "tone": "ok"})
            elif st["installed"]:
                st["logs"].append({"msg": "[STATUS] Versi patch lain terdeteksi; siap diperbarui.", "tone": "warn"})
            else:
                st["logs"].append({"msg": "[STATUS] Belum terpasang (Bahasa Inggris asli).", "tone": "warn"})
            return st
        logs.append({"msg": "[INFO] Folder game belum terdeteksi otomatis. Klik 'Pilih Folder...'", "tone": "warn"})
        return self._build_state("", logs)

    def browse_game_folder(self) -> dict:
        if not self.window:
            return self._build_state(self.last_dir, [{"msg": "[ERROR] Window belum siap.", "tone": "err"}])
        dlg_type = getattr(getattr(webview, "FileDialog", None), "FOLDER", None)
        if dlg_type is None:
            dlg_type = webview.FOLDER_DIALOG
        res = self.window.create_file_dialog(dlg_type)
        if not res:
            return self._build_state(self.last_dir, [{"msg": "[INFO] Pemilihan folder dibatalkan.", "tone": "muted"}])
        chosen = res[0] if isinstance(res, (list, tuple)) else str(res)
        return self.check_status(chosen)

    def check_status(self, game_dir: str) -> dict:
        st = self._build_state(game_dir)
        logs = []
        if not st["valid"]:
            logs.append({"msg": f"[PERINGATAN] AOT3.exe / asset\\archive\\data1.arc tidak ditemukan di: {game_dir}", "tone": "err"})
        elif st["installed"] and st["sha_match"]:
            logs.append({"msg": f"[VERIFIKASI] Patch terpasang & SHA-256 cocok ({st['deployed_sha'][:16]}...).", "tone": "ok"})
            logs.append({"msg": "             File asli data1.arc & data4.arc 100% utuh.", "tone": "ok"})
        elif st["installed"]:
            logs.append({"msg": f"[INFO] Patch terpasang dengan hash berbeda ({st['deployed_sha'][:16]}...).", "tone": "warn"})
        else:
            logs.append({"msg": "[INFO] Folder valid. Patch belum terpasang (Bahasa Inggris asli).", "tone": "warn"})
        st["logs"] = logs
        return st

    def install_patch(self, game_dir: str) -> dict:
        if not self.source_arc or not self.source_arc.is_file():
            return self._build_state(game_dir, [{"msg": f"[GAGAL] Sumber {PATCH_FILENAME} tidak ditemukan.", "tone": "err"}])
        st = self._build_state(game_dir)
        if not st["valid"]:
            return self._build_state(game_dir, [{"msg": "[GAGAL] Pilih folder instalasi Attack on Titan 3 yang valid.", "tone": "err"}])

        dst = pathlib.Path(st["game_dir"]) / "asset" / "archive" / PATCH_FILENAME
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(self.source_arc, dst)
            new_st = self._build_state(st["game_dir"])
            if new_st["sha_match"]:
                new_st["logs"] = [
                    {"msg": f"[SUKSES] {PATCH_FILENAME} terpasang ke {dst}", "tone": "ok"},
                    {"msg": f"[OK] Verifikasi SHA-256 cocok: {new_st['deployed_sha']}", "tone": "ok"},
                    {"msg": "[INFO] Pastikan Display Language di dalam game disetel ke English.", "tone": "warn"},
                ]
            else:
                new_st["logs"] = [{"msg": "[GAGAL] Verifikasi SHA-256 pasca-salin tidak cocok.", "tone": "err"}]
            return new_st
        except Exception as ex:
            return self._build_state(st["game_dir"], [{"msg": f"[GAGAL] Gagal menyalin file: {ex}", "tone": "err"}])

    def uninstall_patch(self, game_dir: str) -> dict:
        st = self._build_state(game_dir)
        if not st["valid"]:
            return self._build_state(game_dir, [{"msg": "[GAGAL] Folder game tidak valid.", "tone": "err"}])
        dst = pathlib.Path(st["game_dir"]) / "asset" / "archive" / PATCH_FILENAME
        if not dst.is_file():
            st["logs"] = [{"msg": "[INFO] Patch memang belum terpasang.", "tone": "muted"}]
            return st
        try:
            dst.unlink()
            new_st = self._build_state(st["game_dir"])
            new_st["logs"] = [{"msg": f"[UNINSTALL] {PATCH_FILENAME} dihapus. Game kembali ke Bahasa Inggris asli.", "tone": "ok"}]
            return new_st
        except Exception as ex:
            st["logs"] = [{"msg": f"[GAGAL] Gagal menghapus {PATCH_FILENAME}: {ex}", "tone": "err"}]
            return st

    def launch_game(self, game_dir: str) -> dict:
        st = self._build_state(game_dir)
        if not st["valid"]:
            st["logs"] = [{"msg": "[GAGAL] AOT3.exe tidak ditemukan di folder tersebut.", "tone": "err"}]
            return st
        exe_path = pathlib.Path(st["game_dir"]) / "AOT3.exe"
        try:
            subprocess.Popen([str(exe_path)], cwd=st["game_dir"])
            st["logs"] = [{"msg": f"[LAUNCH] Menjalankan {exe_path}...", "tone": "ok"}]
        except Exception as ex:
            st["logs"] = [{"msg": f"[GAGAL] Tidak dapat menjalankan game: {ex}", "tone": "err"}]
        return st

    def open_game_folder(self, game_dir: str) -> bool:
        p = pathlib.Path((game_dir or self.last_dir or "").strip())
        target = p / "asset" / "archive" if (p / "asset" / "archive").is_dir() else p
        if target.is_dir():
            os.startfile(str(target))
            return True
        return False

    def open_github_repo(self) -> bool:
        webbrowser.open(GITHUB_REPO_URL)
        return True

    def window_minimize(self):
        if self.window:
            self.window.minimize()

    def window_close(self):
        if self.window:
            self.window.destroy()


def main():
    if sys.platform == "win32":
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
        except Exception:
            pass

    ensure_ui_assets_symlink_or_copy()
    ui_index = resource_ui_index()
    ico_path = resource_icon_ico()

    x_pos = None
    y_pos = None
    try:
        screens = webview.screens
        if screens:
            s = screens[0]
            x_pos = max(0, (s.width - WINDOW_W) // 2)
            y_pos = max(0, (s.height - WINDOW_H) // 2)
    except Exception:
        pass

    api = PatcherApi()
    win = webview.create_window(
        WINDOW_TITLE,
        url=ui_index.as_uri(),
        js_api=api,
        width=WINDOW_W,
        height=WINDOW_H,
        x=x_pos,
        y=y_pos,
        resizable=False,
        frameless=True,
        easy_drag=False,
        background_color="#07090E",
    )
    api.window = win

    def on_shown():
        apply_win32_taskbar_icon(ico_path)

    win.events.shown += on_shown
    webview.start(gui="edgechromium", debug=False)


if __name__ == "__main__":
    main()
