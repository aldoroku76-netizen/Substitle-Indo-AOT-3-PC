# Attack on Titan 3 (PC) — Subtitle & UI Bahasa Indonesia

Patch lokalisasi Bahasa Indonesia penuh (**100% — 732 file teks / 44.424 string aktif**) untuk game PC **Attack on Titan 3** (*Katana Engine / Koei Tecmo*). Dirancang sepenuhnya **non-destruktif** lewat mekanisme arsip override `z_aot3_indo.arc`, sehingga seluruh file asli game tetap utuh tanpa risiko merusak instalasi.

- **Versi Rilis:** `v1.0.0` (Final 100%)
- **Pembuat & Maintainer:** **Timotius** ([`aldoroku76-netizen`](https://github.com/aldoroku76-netizen))
- **Lisensi:** MIT License

---

## Highlight Video Preview (In-Game Cutscene)

[![Preview Cutscene In-Game Bahasa Indonesia](docs/previews/preview_cutscene.gif)](docs/previews/preview_cutscene.mp4)

> Klik animasi di atas atau buka [**`preview_cutscene.mp4`**](docs/previews/preview_cutscene.mp4) untuk menonton video *cutscene* Full HD lengkap dengan audio.

---

## Statistik Translasi Final

Seluruh 9 kategori teks dari paket Bahasa Inggris (`data1.arc` & `data4.arc` DX12) telah diterjemahkan tuntas dan melewati validasi QA otomatis dengan **0 Error**.

| Kategori | Kode | Jumlah File | String Aktif | Cakupan Konten | Status |
| :--- | :---: | :---: | :---: | :--- | :---: |
| Antarmuka & Menu | `GUI` | 165 | 13.798 | Title Menu, Settings, Tutorial, Skill, Gear, Item, HUD, Ensiklopedia | 100% |
| Subtitle Pertempuran | `SV` | 10 | 12.192 | Teriakan tempur, komando regu, dialog aksi & interaksi misi | 100% |
| Percakapan Kamp | `DM` | 128 | 5.517 | Dialog santai harian di markas/distrik bersama seluruh karakter | 100% |
| Event Suara Misi | `VMES` | 95 | 4.175 | Percakapan lapangan & koordinasi selama ekspedisi/misi | 100% |
| Cerita Utama | `MEV` | 119 | 2.883 | Cutscene & event utama alur cerita *Attack on Titan* | 100% |
| Percakapan Real-Time | `RT` | 35 | 2.780 | Peringatan bahaya, radio lapangan, & situasi pertempuran | 100% |
| Event Karakter | `CEV` | 94 | 1.779 | Event bonding & cerita personal tiap karakter | 100% |
| Adegan Plot | `PM` | 69 | 1.190 | Adegan sinematik kunci & monolog cerita | 100% |
| Narasi | `NM` | 17 | 110 | Narasi pembuka, transisi bab, dan ringkasan peristiwa | 100% |
| **Total Keseluruhan** | **ALL** | **732** | **44.424** | **`41.950` string unik terverifikasi • `251` entri DNT • `0` QA Error** | **100%** |

---

## Preview Terjemahan & Galeri In-Game

### 1. Perbandingan Teks Asli (EN) vs Terjemahan (ID)

Terjemahan mengikuti panduan gaya 4 register (`STYLE_GUIDE.md`): luwes dan natural saat dialog santai, tajam dan ringkas di medan tempur, serta baku-sinematis di bagian narasi. Seluruh nama karakter, lokasi/Tembok, jenis Titan, dan `VME` / `Thunder Spear` tetap dipertahankan dalam ejaan resmi game.

| Konteks | Teks Inggris (EN) | Terjemahan Indonesia (ID) |
| :--- | :--- | :--- |
| **Title Menu** | `Continue` / `New Game` / `Load Game` / `Settings` | `Lanjutkan` / `Permainan Baru` / `Muat Permainan` / `Pengaturan` |
| **Settings (Opsi)** | `Prioritize Stability: A setting that reduces camera shake to make motion sickness less likely.` | `Prioritas Stabilitas: Pengaturan untuk mengurangi guncangan kamera agar tidak mudah pusing.` |
| **Tutorial VME** | `Anchor into walls and Titans to cling on to them.` | `Tancapkan jangkar ke dinding dan Titans untuk bergantung padanya.` |
| **Dialog Santai (Sasha)** | `The goddess who brought me bread and water! Thank you, thank you, thank you!` | `Sang dewi yang membawakanku roti dan air! Terima kasih, terima kasih, terima kasih banyak!` |
| **Dialog Kamp (Armin)** | `Oh yes, do you have a minute, actually? There's something I'd like to show you.` | `Oh iya, sebenarnya kamu ada waktu sebentar? Ada yang ingin kutunjukkan padamu.` |
| **Dialog Pertempuran (Eren)** | `I swore I'd wipe you from the face of the earth!` | `Aku bersumpah akan memusnahkan kalian dari muka bumi!` |
| **Dialog Komandan (Levi)** | `This thing is as good as dead.` | `Makhluk ini tinggal tunggu mati.` |
| **Dialog Komandan (Erwin)** | `We'll take the initiative here!` | `Kita rebut inisiatif di sini!` |
| **Narasi / Ensiklopedia** | `Zeke’s scream has turned the Scout soldiers in the Forest of Giant Trees into Pure Titans. Join forces with Levi, drive back the Titans, and defeat Zeke!` | `Teriakan Zeke telah mengubah para prajurit Pengintai di Forest of Giant Trees menjadi Pure Titans. Bergabunglah dengan Levi, halau para Titan, dan kalahkan Zeke!` |

### 2. Galeri Screenshot In-Game (`docs/previews/`)

| Title Menu | Pengaturan & Deskripsi |
| :---: | :---: |
| ![Preview Title Menu](docs/previews/preview_title.jpg) | ![Preview Pengaturan](docs/previews/preview_settings.png) |

| Dialog Cerita / Kamp | Pertempuran VME vs Titan |
| :---: | :---: |
| ![Preview Dialog](docs/previews/preview_dialog.png) | ![Preview Pertempuran](docs/previews/preview_battle.png) |

---

## Keunggulan Teknis

1. **Override *Last-Loaded Wins* (`z_aot3_indo.arc`):** Engine Katana pada `AOT3.exe` memuat seluruh arsip `.arc` di folder `asset\archive\` secara alfabetis dan menimpa entri hash yang sama dari arsip sebelumnya. Penamaan `z_aot3_indo.arc` meng-override aset teks Bahasa Inggris di `data1.arc` maupun override PC DirectX 12 di `data4.arc` dalam satu berkas tunggal.
2. **Nol Modifikasi File Asli:** `data0.arc`–`data4.arc`, `root.rdb`, `root.rdx`, `system.rdb`, dan `system.rdx` tidak disentuh sama sekali. Verifikasi integritas Steam (*Verify Integrity of Game Files*) tetap aman.
3. **Konsistensi DNT & Terminologi Opsi B:** Seluruh **251 istilah DNT** (`dnt_glossary.json`) dan pemetaan faksi militer (`term_mapping.json`: *Pasukan Pengintai*, *Pasukan Penjaga*, *Polisi Militer*, *Korps Kadet*, *Sayap Kebebasan*) dijaga ketat oleh validator QA otomatis.
4. **Integritas Tag Teknis:** Seluruh placeholder mesin (`{{d:0}}`, `{{hero_firstname:0}}`, `{{button:confirm}}`), tag warna `<color>`, aturan jamak `<eu_grammar>`, dan pemisah baris dijaga 100% identik agar tidak memicu crash di dalam game.

---

## Panduan Instalasi

> **Syarat Penting:** Di dalam game, setel **Display Language** ke **English**, karena patch ini menggantikan tabel string Bahasa Inggris.

### Metode 1: Patcher Otomatis GUI (Rekomendasi)
1. Unduh **`AOT3_ID_Patcher_v1.0.0.exe`** dari halaman [GitHub Releases](https://github.com/aldoroku76-netizen/Substitle-Indo-AOT-3-PC/releases/tag/v1.0.0).
2. Jalankan `AOT3_ID_Patcher_v1.0.0.exe`. Aplikasi akan mencari folder instalasi Steam *Attack on Titan 3* secara otomatis (atau pilih manual lewat tombol **Browse...**).
3. Klik **Pasang Subtitle Indonesia**. Patcher akan menyalin `z_aot3_indo.arc` ke `asset\archive\` dan memverifikasi kecocokan SHA-256.
4. Jalankan game dan nikmati *Attack on Titan 3* dalam Bahasa Indonesia.

### Metode 2: Pemasangan Manual (Drop-in ZIP)
1. Unduh **`AOT3_Sub_Indo_v1.0.0_Manual.zip`** dari halaman [GitHub Releases](https://github.com/aldoroku76-netizen/Substitle-Indo-AOT-3-PC/releases/tag/v1.0.0).
2. Ekstrak file `z_aot3_indo.arc`.
3. Salin `z_aot3_indo.arc` ke dalam folder `<Folder Instalasi Game>\asset\archive\`.
4. Pastikan file asli `data1.arc` dan `data4.arc` tetap berada di folder yang sama (jangan dihapus atau ditimpa).

---

## Uninstall / Kembali ke Bahasa Inggris

- **Via Patcher GUI:** Buka `AOT3_ID_Patcher_v1.0.0.exe`, pilih folder game, lalu klik **Uninstall (Kembali ke EN)**.
- **Via Manual:** Hapus file `z_aot3_indo.arc` dari `<Folder Instalasi Game>\asset\archive\`. Game langsung kembali ke Bahasa Inggris bawaan.

---

## Troubleshooting

- **Teks masih Bahasa Inggris setelah patch terpasang:**
  1. Periksa menu **Display Language** di Title Menu game — pastikan terpilih **English**, bukan bahasa lain.
  2. Pastikan `z_aot3_indo.arc` berada tepat di `<Folder Game>\asset\archive\z_aot3_indo.arc` (bukan di root folder game).
  3. Verifikasi checksum SHA-256 berkas terhadap `SHA256SUMS.txt`.
- **Windows SmartScreen memunculkan peringatan saat membuka `.exe`:**
  - Aplikasi ini tidak ditandatangani sertifikat komersial (*unsigned PyInstaller binary*). Klik **More info → Run anyway**, atau gunakan **Metode 2 (Manual ZIP)** yang hanya berisi satu berkas data `z_aot3_indo.arc`.
- **Save data hilang atau rusak?**
  - Patch ini hanya memodifikasi tabel string tampilan (`asset\archive\z_aot3_indo.arc`) dan tidak menyentuh format save data sama sekali.

---

## Struktur Repositori

- `README.md` — Dokumentasi proyek, statistik, preview, dan panduan pasang.
- `STYLE_GUIDE.md` — Panduan gaya bahasa 4-register dan konvensi penulisan dialog.
- `dnt_glossary.json` — Daftar 251 entri *Do Not Translate* (karakter, lokasi/Tembok, varian Titan, gear khas).
- `term_mapping.json` — Pemetaan istilah faksi & terminologi Opsi B.
- `speaker_profiles.json` — Profil gaya bicara 66 ID karakter utama.
- `scripts/aot3_patcher_gui.py` & `scripts/launcher_ui/` — Kode sumber launcher GUI PyWebView (Edge WebView2) dark glassmorphism dengan smooth scroll Lenis.
- `scripts/prepare_launcher_assets.py` — Skrip generator aset ikon multi-resolusi (`.ico`, `.png`) dan background `.webp`.
- `scripts/qa_validator.py` — Skrip pemeriksa kualitas tag, DNT, dan konsistensi istilah.
- `scripts/rollback.py` — Skrip rollback dan verifikasi integritas berkas game.
- `docs/previews/` — Aset tangkapan layar *in-game*.

---

## Disclaimer & Kredit

- **Disclaimer:** Proyek ini adalah karya lokalisasi penggemar (*fan translation*) non-komersial dan tidak berafiliasi dengan pengembang maupun pemegang lisensi resmi. Seluruh hak cipta game *Attack on Titan 3* merupakan milik **KOEI TECMO GAMES**, serta waralaba *Attack on Titan / Shingeki no Kyojin* merupakan milik **Hajime Isayama** dan **Kodansha**. Repositori ini tidak mendistribusikan file eksekutabel maupun aset berhak cipta dari game asli.
- **Kredit:** Dikembangkan dan dikemas oleh **Timotius** ([`aldoroku76-netizen`](https://github.com/aldoroku76-netizen)) di bawah lisensi MIT.
