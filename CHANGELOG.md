# Changelog

Seluruh perubahan penting pada proyek **Subtitle & UI Bahasa Indonesia Attack on Titan 3 (PC)** dicatat dalam berkas ini.

## [v1.0.0] - 2026-12-13
### Rilis Penuh 100% (732 / 732 File Teks)
- **Cakupan Penuh:** Seluruh 732 file teks Bahasa Inggris (`44.424` string aktif / `41.950` string unik) selesai diterjemahkan ke Bahasa Indonesia di semua 9 kategori (`GUI`, `SV`, `DM`, `VMES`, `MEV`, `RT`, `CEV`, `PM`, `NM`).
- **Arsitektur Non-Destruktif:** Seluruh override teks dikemas ke dalam satu arsip standalone `z_aot3_indo.arc` (`7.772.608` byte) tanpa menyentuh atau memodifikasi file asli game (`data1.arc`, `data4.arc`, `root.rdb`, `root.rdx`, `system.rdb`, `system.rdx`).
- **Kualitas Bahasa & Konsistensi:**
  - Mengikuti panduan gaya 4 register (`STYLE_GUIDE.md`) untuk UI/Menu, dialog santai, dialog tempur/komando, dan narasi/ensiklopedia.
  - Menerapkan pemetaan karakter pada 66 `speaker_id` utama (`speaker_profiles.json`) agar nada bicara tiap tokoh sesuai kepribadian masing-masing.
  - Mengunci **251 istilah DNT** (`dnt_glossary.json`) untuk nama karakter, lokasi/distrik/Wall, jenis Titan, dan perlengkapan khas (`VME`/`ODM Gear`, `Thunder Spear`).
  - Menerapkan saduran konsisten Opsi B (`term_mapping.json`: `Pasukan Pengintai`, `Pasukan Penjaga`, `Polisi Militer`, `Korps Kadet`, `Sayap Kebebasan`, `Tengkuk`, `Suar Asap`).
- **Validasi QA:** Lolos pemeriksaan otomatis `qa_validator.py` pada seluruh 732 file dengan **0 Errors** (integritas placeholder `{{...}}`, tag warna `<color>`, `<eu_grammar>`, newline, dan aturan DNT/Opsi B terjaga).
- **Paket Distribusi Publik:**
  - `AOT3_ID_Patcher_v1.0.0.exe` (launcher GUI PyWebView / Edge WebView2 dark glassmorphism dengan smooth scroll Lenis, membundel `z_aot3_indo.arc`, auto-detect Steam, verifikasi SHA-256, tombol Mainkan AOT 3, & uninstall 1 klik).
  - `AOT3_Sub_Indo_v1.0.0_Manual.zip` (arsip manual berisi `z_aot3_indo.arc` dan `CARA_PASANG.txt`).
  - `SHA256SUMS.txt` untuk verifikasi integritas berkas.
