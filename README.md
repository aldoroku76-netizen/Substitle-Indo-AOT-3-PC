# Attack on Titan 3 (PC) | Subtitle & UI Bahasa Indonesia

Patch lokalisasi Bahasa Indonesia penuh (**100%: 732 file teks / 44.424 string aktif**) untuk game PC **Attack on Titan 3** (*Katana Engine / Koei Tecmo*). Patch ini bekerja lewat mekanisme arsip override `z_aot3_indo.arc` sehingga seluruh file asli game tetap utuh tanpa menyentuh instalasi bawaan.

- **Versi Rilis:** `v1.0.0` (Final 100%)
- **Pembuat & Maintainer:** **Timotius** ([`aldoroku76-netizen`](https://github.com/aldoroku76-netizen))
- **Lisensi:** MIT License

---

## Highlight Video Preview (In-Game Cutscene)

<p align="center">
  <a href="docs/previews/preview_cutscene.mp4">
    <img src="docs/previews/preview_cutscene.gif" alt="Preview Cutscene In-Game Bahasa Indonesia" width="100%" />
  </a>
</p>

> Klik animasi di atas atau buka [**`preview_cutscene.mp4`**](docs/previews/preview_cutscene.mp4) untuk menonton video *cutscene* Full HD lengkap dengan audio.

---

## Statistik Translasi Final

Seluruh 9 kategori teks dari paket Bahasa Inggris (`data1.arc` & `data4.arc` DX12) sudah diterjemahkan tuntas dan lulus validasi QA otomatis dengan **0 Error**.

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

Terjemahan mengikuti panduan gaya 4 register (`STYLE_GUIDE.md`): santai untuk dialog harian, singkat untuk medan tempur, tegas untuk komando, dan sinematis untuk narasi. Nama karakter, lokasi/Tembok, jenis Titan, `VME`, dan `Thunder Spear` tetap memakai ejaan resmi game.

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
| <img src="docs/previews/preview_title.jpg" alt="Preview Title Menu" width="100%" /> | <img src="docs/previews/preview_settings.png" alt="Preview Pengaturan" width="100%" /> |

| Dialog Cerita / Kamp | Pertempuran VME vs Titan |
| :---: | :---: |
| <img src="docs/previews/preview_dialog.png" alt="Preview Dialog" width="100%" /> | <img src="docs/previews/preview_battle.png" alt="Preview Pertempuran" width="100%" /> |

---

## Keunggulan Teknis

1. **Override *Last-Loaded Wins* (`z_aot3_indo.arc`):** Engine Katana pada `AOT3.exe` memuat seluruh arsip `.arc` di `asset\archive\` secara alfabetis dan menimpa hash yang sama dari arsip sebelumnya. Satu file `z_aot3_indo.arc` menimpa tabel teks Bahasa Inggris di `data1.arc` serta override PC DirectX 12 di `data4.arc`.
2. **Nol Modifikasi File Asli:** `data0.arc` sampai `data4.arc`, `root.rdb`, `root.rdx`, `system.rdb`, dan `system.rdx` tetap 100% utuh. Fitur *Verify Integrity of Game Files* di Steam tetap aman.
3. **Konsistensi DNT & Terminologi Opsi B:** Validator QA menjaga **251 istilah DNT** (`dnt_glossary.json`) dan pemetaan faksi militer (`term_mapping.json`: *Pasukan Pengintai*, *Pasukan Penjaga*, *Polisi Militer*, *Korps Kadet*, *Sayap Kebebasan*).
4. **Integritas Tag Teknis:** Seluruh placeholder mesin (`{{d:0}}`, `{{hero_firstname:0}}`, `{{button:confirm}}`), tag warna `<color>`, aturan jamak `<eu_grammar>`, dan pemisah baris tetap utuh agar game tidak crash.

---

## Panduan Instalasi

> **Syarat Penting:** Setel **Display Language** di dalam game ke **English**, karena patch ini menimpa tabel string Bahasa Inggris.

### Metode 1: Patcher Otomatis GUI (Rekomendasi)
1. Unduh **`AOT3_ID_Patcher_v1.0.0.exe`** dari halaman [GitHub Releases](https://github.com/aldoroku76-netizen/Substitle-Indo-AOT-3-PC/releases/tag/v1.0.0).
2. Jalankan `AOT3_ID_Patcher_v1.0.0.exe`. Launcher mencari folder instalasi *Attack on Titan 3* lewat **Auto-Detect** (atau pilih manual lewat tombol **Pilih Folder...**).
3. Klik **Pasang Subtitle Indonesia**. Patcher menyalin `z_aot3_indo.arc` ke `asset\archive\` dan mengecek kecocokan SHA-256.
4. Klik **Mainkan AOT 3** atau jalankan game seperti biasa.

### Metode 2: Pemasangan Manual (Drop-in ZIP)
1. Unduh **`AOT3_Sub_Indo_v1.0.0_Manual.zip`** dari halaman [GitHub Releases](https://github.com/aldoroku76-netizen/Substitle-Indo-AOT-3-PC/releases/tag/v1.0.0).
2. Ekstrak file `z_aot3_indo.arc`.
3. Salin `z_aot3_indo.arc` ke dalam folder `<Folder Instalasi Game>\asset\archive\`.
4. Biarkan file asli `data1.arc` dan `data4.arc` tetap di folder tersebut (jangan hapus atau timpa).

---

## Uninstall / Kembali ke Bahasa Inggris

- **Via Patcher GUI:** Buka `AOT3_ID_Patcher_v1.0.0.exe`, pastikan folder game terpilih, lalu klik **Uninstall (Kembali ke EN)**.
- **Via Manual:** Hapus file `z_aot3_indo.arc` dari `<Folder Instalasi Game>\asset\archive\`. Game langsung kembali ke Bahasa Inggris bawaan.

---

## Troubleshooting

- **Teks masih Bahasa Inggris setelah patch terpasang:**
  1. Cek menu **Display Language** di Title Menu game dan pilih **English**.
  2. Pastikan `z_aot3_indo.arc` berada tepat di `<Folder Game>\asset\archive\z_aot3_indo.arc` (bukan di root folder game).
  3. Cocokkan checksum SHA-256 file terhadap `SHA256SUMS.txt`.
- **Windows SmartScreen memunculkan peringatan saat membuka `.exe`:**
  - Binary ini tidak memakai sertifikat berbayar (*unsigned PyInstaller binary*). Klik **More info -> Run anyway**, atau pakai **Metode 2 (Manual ZIP)** yang hanya berisi `z_aot3_indo.arc`.
- **Apakah save data aman?**
  - Aman. Patch ini hanya menimpa string tampilan (`asset\archive\z_aot3_indo.arc`) dan tidak menyentuh file save.

---

## Struktur Repositori

- `README.md` : Dokumentasi proyek, statistik, preview, dan panduan pasang.
- `STYLE_GUIDE.md` : Panduan gaya bahasa 4-register dan konvensi dialog.
- `dnt_glossary.json` : Daftar 251 entri *Do Not Translate* (karakter, lokasi/Tembok, varian Titan, gear khas).
- `term_mapping.json` : Pemetaan istilah faksi & terminologi Opsi B.
- `speaker_profiles.json` : Profil gaya bicara 66 ID karakter utama.
- `scripts/aot3_patcher_gui.py` & `scripts/launcher_ui/` : Kode sumber launcher GUI PyWebView (Edge WebView2) dark glassmorphism dengan smooth scroll Lenis.
- `scripts/prepare_launcher_assets.py` : Skrip generator aset ikon multi-resolusi (`.ico`, `.png`) dan background `.webp`.
- `scripts/qa_validator.py` : Skrip validasi tag, DNT, dan konsistensi istilah.
- `scripts/rollback.py` : Skrip rollback dan verifikasi integritas file game.
- `docs/previews/` : Aset tangkapan layar & video preview *in-game*.

---

## Disclaimer & Kredit

- **Disclaimer:** Proyek ini adalah karya lokalisasi penggemar (*fan translation*) non-komersial dan tidak berafiliasi dengan pengembang maupun pemegang lisensi resmi. Hak cipta game *Attack on Titan 3* dimiliki oleh **KOEI TECMO GAMES**, dan waralaba *Attack on Titan / Shingeki no Kyojin* dimiliki oleh **Hajime Isayama** serta **Kodansha**. Repositori ini tidak mendistribusikan file eksekutabel maupun aset berhak cipta dari game asli.
- **Kredit:** Dikembangkan dan dikemas oleh **Timotius** ([`aldoroku76-netizen`](https://github.com/aldoroku76-netizen)) di bawah lisensi MIT.
