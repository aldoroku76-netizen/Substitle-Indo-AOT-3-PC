#!/usr/bin/env python3
"""
Attack on Titan 3 (PC) — Patcher Subtitle Bahasa Indonesia (Non-Destruktif)
Karya: Timotius (aldoroku76-netizen) | Lisensi: MIT

Menginstal atau menghapus arsip patch `z_aot3_indo.arc` ke `<Folder Game>\\asset\\archive\\`
tanpa memodifikasi file asli game (`data1.arc`, `data4.arc`, `root.rdb`).
"""

import hashlib
import os
import pathlib
import re
import shutil
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

PATCH_FILENAME = "z_aot3_indo.arc"
APP_TITLE = "Attack on Titan 3 (PC) — Patcher Subtitle Indonesia v1.0.0"
AUTHOR_CREDIT = "Timotius (aldoroku76-netizen) • MIT License"


def resource_arc_path() -> pathlib.Path | None:
    candidates = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(pathlib.Path(meipass) / PATCH_FILENAME)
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


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def is_valid_game_dir(path_str: str | pathlib.Path) -> bool:
    if not path_str:
        return False
    p = pathlib.Path(path_str)
    return (p / "AOT3.exe").is_file() and (p / "asset" / "archive" / "data1.arc").is_file()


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
        if is_valid_game_dir(c):
            return str(c)
    return ""


class PatcherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("680x500")
        self.minsize(640, 470)
        self.resizable(False, False)

        self.bg_root = "#12151A"
        self.bg_card = "#1B2028"
        self.bg_input = "#101318"
        self.fg_primary = "#E6E8EC"
        self.fg_muted = "#9BA3B0"
        self.accent_green = "#2E7D4F"
        self.accent_green_hover = "#38945E"
        self.accent_red = "#9E3B3B"
        self.accent_slate = "#2D3542"
        self.border_col = "#2B323D"

        self.configure(bg=self.bg_root)
        self.game_dir_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Menyiapkan pemeriksaan...")
        self.source_arc = resource_arc_path()
        self.source_sha = ""
        self._busy = False

        self._build_ui()
        self._init_paths()

    def _build_ui(self):
        outer = tk.Frame(self, bg=self.bg_root, padx=22, pady=18)
        outer.pack(fill="both", expand=True)

        # Header
        hdr = tk.Frame(outer, bg=self.bg_root)
        hdr.pack(fill="x", pady=(0, 12))
        tk.Label(
            hdr,
            text="ATTACK ON TITAN 3 (PC) — SUBTITLE INDONESIA",
            font=("Segoe UI Semibold", 14),
            bg=self.bg_root,
            fg=self.fg_primary,
            anchor="w",
        ).pack(fill="x")
        tk.Label(
            hdr,
            text="Patch Non-Destruktif v1.0.0 • File asli game (data1.arc / data4.arc) tetap 100% utuh",
            font=("Segoe UI", 9),
            bg=self.bg_root,
            fg=self.fg_muted,
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

        # Folder Game Card
        card_dir = tk.Frame(outer, bg=self.bg_card, highlightbackground=self.border_col, highlightthickness=1, padx=14, pady=12)
        card_dir.pack(fill="x", pady=(0, 12))

        tk.Label(
            card_dir,
            text="Folder Instalasi Game (berisi AOT3.exe)",
            font=("Segoe UI Semibold", 9),
            bg=self.bg_card,
            fg=self.fg_primary,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        row_dir = tk.Frame(card_dir, bg=self.bg_card)
        row_dir.pack(fill="x")

        self.dir_entry = tk.Entry(
            row_dir,
            textvariable=self.game_dir_var,
            font=("Consolas", 9),
            bg=self.bg_input,
            fg=self.fg_primary,
            insertbackground=self.fg_primary,
            relief="flat",
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        self.dir_entry.pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 8))

        tk.Button(
            row_dir,
            text="Browse...",
            command=self._browse_dir,
            font=("Segoe UI", 9),
            bg=self.accent_slate,
            fg=self.fg_primary,
            activebackground="#3A4454",
            activeforeground=self.fg_primary,
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            row_dir,
            text="Auto-Detect",
            command=self._auto_detect,
            font=("Segoe UI", 9),
            bg=self.accent_slate,
            fg=self.fg_primary,
            activebackground="#3A4454",
            activeforeground=self.fg_primary,
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
        ).pack(side="left")

        # Action Buttons
        btn_row = tk.Frame(outer, bg=self.bg_root)
        btn_row.pack(fill="x", pady=(0, 12))

        self.btn_install = tk.Button(
            btn_row,
            text="Pasang Subtitle Indonesia",
            command=self._install_patch,
            font=("Segoe UI Semibold", 10),
            bg=self.accent_green,
            fg="#FFFFFF",
            activebackground=self.accent_green_hover,
            activeforeground="#FFFFFF",
            relief="flat",
            padx=16,
            pady=9,
            cursor="hand2",
        )
        self.btn_install.pack(side="left", fill="x", expand=True, padx=(0, 8))

        self.btn_uninstall = tk.Button(
            btn_row,
            text="Uninstall (Kembali ke EN)",
            command=self._uninstall_patch,
            font=("Segoe UI", 9),
            bg=self.accent_red,
            fg="#FFFFFF",
            activebackground="#B54646",
            activeforeground="#FFFFFF",
            relief="flat",
            padx=14,
            pady=9,
            cursor="hand2",
        )
        self.btn_uninstall.pack(side="left", padx=(0, 8))

        self.btn_check = tk.Button(
            btn_row,
            text="Cek Status & Integritas",
            command=self._check_status,
            font=("Segoe UI", 9),
            bg=self.accent_slate,
            fg=self.fg_primary,
            activebackground="#3A4454",
            activeforeground=self.fg_primary,
            relief="flat",
            padx=14,
            pady=9,
            cursor="hand2",
        )
        self.btn_check.pack(side="left")

        # Log / Status Panel
        card_log = tk.Frame(outer, bg=self.bg_card, highlightbackground=self.border_col, highlightthickness=1, padx=14, pady=10)
        card_log.pack(fill="both", expand=True, pady=(0, 10))

        tk.Label(
            card_log,
            text="Status & Log Verifikasi",
            font=("Segoe UI Semibold", 9),
            bg=self.bg_card,
            fg=self.fg_primary,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.log_box = tk.Text(
            card_log,
            height=9,
            font=("Consolas", 9),
            bg=self.bg_input,
            fg=self.fg_primary,
            relief="flat",
            wrap="word",
            state="disabled",
            highlightbackground=self.border_col,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        self.log_box.pack(fill="both", expand=True)

        # Notes & Footer
        note = tk.Label(
            outer,
            text="PENTING: Di dalam game, pastikan Bahasa Tampilan (Display Language) disetel ke English agar patch aktif.",
            font=("Segoe UI", 8),
            bg=self.bg_root,
            fg="#D7B46A",
            anchor="w",
        )
        note.pack(fill="x", pady=(0, 4))

        ftr = tk.Frame(outer, bg=self.bg_root)
        ftr.pack(fill="x")
        tk.Label(
            ftr,
            textvariable=self.status_var,
            font=("Segoe UI", 8),
            bg=self.bg_root,
            fg=self.fg_muted,
            anchor="w",
        ).pack(side="left")
        tk.Label(
            ftr,
            text=AUTHOR_CREDIT,
            font=("Segoe UI", 8),
            bg=self.bg_root,
            fg=self.fg_muted,
            anchor="e",
        ).pack(side="right")

    def _log(self, msg: str):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _set_busy(self, busy: bool):
        self._busy = busy
        state = "disabled" if busy else "normal"
        self.btn_install.configure(state=state)
        self.btn_uninstall.configure(state=state)
        self.btn_check.configure(state=state)

    def _init_paths(self):
        if self.source_arc and self.source_arc.is_file():
            self.source_sha = sha256_file(self.source_arc)
            sz_mb = self.source_arc.stat().st_size / (1024 * 1024)
            self._log(f"[OK] Sumber patch siap: {PATCH_FILENAME} ({sz_mb:.2f} MB)")
            self._log(f"     SHA-256: {self.source_sha}")
        else:
            self._log(f"[ERROR] File {PATCH_FILENAME} tidak ditemukan di dalam paket patcher!")
            self.status_var.set("Sumber patch hilang")

        found = detect_game_dir()
        if found:
            self.game_dir_var.set(found)
            self._log(f"[OK] Folder game terdeteksi otomatis: {found}")
        else:
            self._log("[INFO] Folder game belum terdeteksi otomatis. Silakan klik Browse...")
        self._check_status(quiet_missing=True)

    def _browse_dir(self):
        chosen = filedialog.askdirectory(title="Pilih Folder Instalasi Attack on Titan 3")
        if chosen:
            self.game_dir_var.set(chosen)
            self._check_status()

    def _auto_detect(self):
        found = detect_game_dir()
        if found:
            self.game_dir_var.set(found)
            self._log(f"[AUTO-DETECT] Ditemukan: {found}")
            self._check_status()
        else:
            messagebox.showwarning(
                "Tidak Ditemukan",
                "Folder Attack on Titan 3 tidak ditemukan di lokasi standar Steam.\n"
                "Silakan pilih folder game secara manual lewat tombol Browse.",
            )

    def _validate_target_dir(self) -> pathlib.Path | None:
        gdir = pathlib.Path(self.game_dir_var.get().strip())
        if not is_valid_game_dir(gdir):
            messagebox.showerror(
                "Folder Tidak Valid",
                "Folder yang dipilih tidak valid.\nPastikan berisi AOT3.exe dan asset\\archive\\data1.arc.",
            )
            return None
        return gdir

    def _check_status(self, quiet_missing: bool = False):
        raw = self.game_dir_var.get().strip()
        if not raw:
            self.status_var.set("Pilih folder game terlebih dahulu")
            return
        gdir = pathlib.Path(raw)
        if not is_valid_game_dir(gdir):
            self.status_var.set("Folder game belum valid")
            if not quiet_missing:
                self._log(f"[PERINGATAN] AOT3.exe / data1.arc tidak ditemukan di: {gdir}")
            return

        arc_dir = gdir / "asset" / "archive"
        patch_dst = arc_dir / PATCH_FILENAME
        d4_ok = (arc_dir / "data4.arc").is_file()

        self._log("--- Pemeriksaan Status & Integritas ---")
        self._log(f"  Folder Game : {gdir}")
        self._log(f"  File Asli   : data1.arc [ADA], data4.arc [{'ADA' if d4_ok else 'TIDAK ADA'}]")
        if patch_dst.is_file():
            got_sha = sha256_file(patch_dst)
            if self.source_sha and got_sha == self.source_sha:
                self._log(f"  Patch Sub ID: TERPASANG & SHA-256 COCOK ({got_sha[:16]}...)")
                self.status_var.set("Status: Terpasang & Terverifikasi")
            else:
                self._log(f"  Patch Sub ID: TERPASANG (versi berbeda, SHA-256: {got_sha[:16]}...)")
                self.status_var.set("Status: Terpasang (Versi Lain)")
        else:
            self._log("  Patch Sub ID: BELUM TERPASANG (Bahasa Inggris Asli)")
            self.status_var.set("Status: Belum Terpasang (English Asli)")

    def _install_patch(self):
        if self._busy:
            return
        if not self.source_arc or not self.source_arc.is_file():
            messagebox.showerror("Error", f"Berkas {PATCH_FILENAME} tidak ditemukan.")
            return
        gdir = self._validate_target_dir()
        if not gdir:
            return

        dst = gdir / "asset" / "archive" / PATCH_FILENAME
        self._set_busy(True)
        self.status_var.set("Memasang z_aot3_indo.arc...")
        self._log(f"[PROSES] Menyalin {PATCH_FILENAME} ke {dst}...")

        def worker():
            try:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(self.source_arc, dst)
                dst_sha = sha256_file(dst)
                ok = (dst_sha == self.source_sha)
                self.after(0, lambda: self._on_install_done(ok, dst, dst_sha, None))
            except Exception as ex:
                self.after(0, lambda: self._on_install_done(False, dst, "", ex))

        threading.Thread(target=worker, daemon=True).start()

    def _on_install_done(self, ok: bool, dst: pathlib.Path, dst_sha: str, err: Exception | None):
        self._set_busy(False)
        if err is not None:
            self._log(f"[GAGAL] Gagal memasang patch: {err}")
            self.status_var.set("Pemasangan gagal")
            messagebox.showerror("Gagal Memasang", f"Terjadi kesalahan saat menyalin file:\n{err}")
            return
        if not ok:
            self._log(f"[GAGAL] SHA-256 tidak cocok! Expected {self.source_sha}, got {dst_sha}")
            self.status_var.set("Verifikasi SHA-256 gagal")
            messagebox.showerror("Verifikasi Gagal", "Checksum file hasil salin tidak cocok. Silakan coba lagi.")
            return

        self._log(f"[SUKSES] Patch terpasang & SHA-256 terverifikasi: {dst_sha}")
        self.status_var.set("Status: Terpasang & Terverifikasi")
        messagebox.showinfo(
            "Berhasil Dipasang",
            "Subtitle Bahasa Indonesia berhasil dipasang!\n\n"
            "File asli game tetap utuh. Pastikan di menu game Display Language disetel ke English.",
        )

    def _uninstall_patch(self):
        if self._busy:
            return
        gdir = self._validate_target_dir()
        if not gdir:
            return
        dst = gdir / "asset" / "archive" / PATCH_FILENAME
        if not dst.is_file():
            self._log("[INFO] Patch memang belum terpasang (tidak ada file yang perlu dihapus).")
            self.status_var.set("Status: Belum Terpasang (English Asli)")
            messagebox.showinfo("Info", "Patch Subtitle Indonesia tidak terpasang di folder tersebut.")
            return

        if not messagebox.askyesno(
            "Konfirmasi Uninstall",
            f"Hapus {PATCH_FILENAME} dan kembalikan game ke Bahasa Inggris asli?",
        ):
            return

        try:
            dst.unlink()
            self._log(f"[UNINSTALL] Berhasil menghapus {dst}. Game kembali ke Bahasa Inggris asli.")
            self.status_var.set("Status: Belum Terpasang (English Asli)")
            messagebox.showinfo("Uninstall Selesai", "Patch berhasil dihapus. Game kembali ke Bahasa Inggris asli.")
        except Exception as ex:
            self._log(f"[GAGAL] Tidak dapat menghapus {dst}: {ex}")
            messagebox.showerror("Gagal Uninstall", f"Gagal menghapus file:\n{ex}")


def main():
    app = PatcherApp()
    app.mainloop()


if __name__ == "__main__":
    main()
