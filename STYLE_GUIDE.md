# Style Guide Translasi Bahasa Indonesia — Attack on Titan 3

**Referensi Gaya Utama:** Project Translasi Bahasa Indonesia *Dynasty Warriors: Origins* (`ref_dwo\ENG\LINKDATA_LANG_ENG.BIN`, 17.472 string unik Bahasa Indonesia yang dianalisis; 76 sampel terkurasi di `work\dwo_style_samples.json`).  
**Target Kualitas:** Bahasa Indonesia yang **natural, luwes, ekspresif, dan enak dibaca gamer**, jauh dari kesan kaku/baku terjemahan mesin, namun tetap menjaga bobot dramatis dunia *Attack on Titan*.

---

## 1. Filosofi & Pola Utama dari Referensi DW Origins

Berdasarkan analisis kuantitatif terhadap 17.472 string Bahasa Indonesia di `LINKDATA_LANG_ENG.BIN`:

| Aspek | Distribusi di DW Origins | Aturan untuk Attack on Titan 3 |
| :--- | :--- | :--- |
| **Kata Ganti Orang 1** | `aku` (8.875) vs `saya` (66) vs `gue` (2) | Gunakan **`aku`** sebagai standar utama di hampir semua dialog. Hindari `gue/lo` (terlalu slang Jakarta). `saya` hanya untuk situasi sangat formal (laporan militer resmi ke atasan tinggi / pejabat kerajaan). |
| **Kata Ganti Orang 2** | `kamu` (3.902) & `kau` (1.342) vs `Anda` (527) | Gunakan **`kamu`** untuk dialog santai/sebaya, **`kau`** untuk nada tegang/konfrontatif/berwibawa (Levi, Erwin, Kenny, Keith Shadis, musuh), **`kalian`** untuk jamak, dan **`Anda`** *hanya* di menu/pengaturan sistem formal (atau gunakan bentuk pasif/imperatif agar ringkas). |
| **Negasi & Keterangan** | `nggak` (1.725) + `gak` (1.296) vs `tidak` (1.315) + `tak` (589); `udah` (1.174) vs `sudah` (1.065) | **Register dinamis:** gunakan `nggak`/`gak` dan `udah` di dialog kasual/emosional; gunakan `tidak`/`tak` dan `sudah` di narasi, pidato komandan, dan menu sistem resmi. Konsisten pakai **`nggak`** (atau `gak` secara sengaja untuk karakter yang lebih ceplas-ceplos, jangan campur acak dalam satu kalimat). |
| **Partikel Percakapan** | `banget` (858), `cuma` (597), `bikin` (577), `kayak` (553), `sih` (383), `dong` (329), `nih` (245), `gimana` (239), `deh` (187), `kok` (139) | Gunakan partikel secukupnya pada dialog karakter agar terasa hidup (bukan seperti naskah berita), terutama untuk Jean, Connie, Sasha, Hange, Eren, dan percakapan kamp harian (`DM`). |
| **Istilah Mekanik Game** | Istilah akrab gamer dibiarkan Inggris (`Base Gauge`, `Morale`, `Photo Mode`, `Health`, `Parry`, `Damage`, `Battle Area`) | Istilah mekanik/HUD yang sudah familier bagi gamer Indonesia boleh dipertahankan dalam Bahasa Inggris atau diserap natural agar tidak membingungkan pemain, sedangkan penjelasan aksinya ditulis luwes. |

---

## 2. Panduan Nada per Kategori Teks

### A. UI, Menu, & Pengaturan (`StringType_GUI`, `TitleMenuText`, `PauseMenuItemText`)
- **Label Tombol & Menu:** Singkat, padat, langsung paham, tanpa kepanjangan yang bikin teks meluber keluar kotak UI.
  - Contoh: `New Game` → `Permainan Baru`, `Load Game` → `Muat Permainan`, `Save Game` → `Simpan Permainan`, `Options` → `Pengaturan`, `Abandon Mission` → `Batalkan Misi`, `Return to Title Screen` → `Kembali ke Layar Judul`.
- **Tutorial & Tips Gameplay:** Mengikuti gaya DW Origins yang komunikatif, jelas, tidak bertele-tele, dan langsung memberi arahan praktis.
  - *Patokan DWO:* `"Naikin Morale kawan kadang udah cukup kok buat nyelametin mereka dari situasi sulit, gak perlu kamu samperin langsung juga gak apa-apa."`
  - *Patokan DWO:* `"Pilih difficulty level yang pas buat kamu. Level ini nggak ngaruh ke jalan cerita kok, dan kamu bisa ganti kapan aja setelah gamenya mulai."`
  - *Adaptasi AOT3:* Untuk teks peringatan sistem/pengaturan teknis (grafis, save data, error), pakai nada jelas-netral (semi-formal). Untuk tips pertempuran/tutorial, boleh sedikit lebih luwes & langsung menyapa pemain (`kamu` / kalimat perintah aktif).

### B. Dialog Santai & Percakapan Kamp (`StringType_DM`, `StringType_CEV`, sebagian `VMES`)
- Mengalir seperti percakapan anime/game sub Indonesia yang bagus — tidak kaku seperti buku teks!
- Bebas memakai kalimat pendek, jeda elipsis (`...`), seru (`!`), dan kata kerja lisan natural (`ngomong`, `bikin`, `tau`, `samperin`, `kelihatan`, `kayaknya`).
- *Patokan DWO:*
  - `"Aku gak tau kamu siapa, tapi makasih ya."`
  - `"Hei, kamu gak apa-apa?"`
  - `"Ha ha, masa sih? Kayaknya kamu bener."`
  - `"Kalau nggak beli, jangan ngalangin jalan. Minggir sana."`
  - `"Maafin aku! Keluargaku udah berhari-hari gak makan."`

### C. Dialog Tegang, Pertempuran, & Komando (`StringType_SV`, `StringType_RT`, `StringType_MEV`)
- **Pendek, tajam, punchy!** Di tengah pertempuran *Vertical Maneuvering* melawan Titan, pemain hanya punya 1–2 detik untuk melirik subtitle.
- Bedakan tegas **suara karakter** (character voice):
  1. **Komandan / Berwibawa / Disiplin** (Erwin Smith, Dot Pyxis, Darius Zackly, Keith Shadis, Magath): Tegas, berwibawa, pakai `kau`/`kalian`, `tidak`/`tak`, komando jelas tanpa slang lembek.
     - *Patokan DWO:* `"Kita mendominasi mereka. Teruslah maju!"` / `"Sepertinya kemenangan akan menjadi milik kita! Pertahankan momentum."`
  2. **Dingin / Tajam / Tanpa Basa-Basi** (Levi Ackerman, Mikasa Ackerman, Annie Leonhart, Kenny): Kalimat irit kata, lugas, menusuk. Levi boleh melontarkan umpatan ringan yang pas karakter (`sialan`, `brengsek`, `sampah`) bila sumber Inggrisnya memang kasar/sinis.
     - *Patokan DWO:* `"Tempat yang sampah banget."` / `"Cih, aku gak bisa mati kayak gini... Aku harus mundur."`
  3. **Panas / Emosional / Tempur Garis Depan** (Eren Yeager, Jean Kirstein, Connie Springer, Reiner, Porco): Penuh emosi, cepat, terasa mendesak.
     - *Patokan DWO:* `"Situasinya makin parah... Sialan, kita harus lakuin sesuatu!"` / `"Semua udah siap? Kalo gitu, ikutin aku!"` / `"Sekarang! Habisi musuh itu!"`
  4. **Analitis / Cerdas / Antusias** (Armin Arlert, Hange Zoë, Erwin dalam diskusi strategi): Jelas, terstruktur, tetap alami. Hange lebih ekspresif & antusias saat membahas Titan.

### D. Narasi, Ensiklopedia, & Sinopsis Cerita (`StringType_MEV` narasi, `Encyclopedia`, `Gallery`)
- Bahasa Indonesia baku yang **hidup dan sinematis** — bukan kaku dan bukan slang!
- Gunakan pilihan kata berdaya dramatis seperti di referensi DW Origins (`belaka`, `kian`, `menggema`, `terpaksa`, `memohon`, `berbaris`, `tanpa pengecualian`).
- *Patokan DWO:*
  - `"Para pengikut Dong Zhuo menggunakan kekuatan dan wewenang mereka untuk menindas rakyat jelata, memuaskan nafsu bejat mereka dengan rakus. Jalanan Luoyang bergema dengan tangisan kekerasan, penderitaan, dan maut."`
  - `"Setelah kehilangan pemimpin dan pahlawan mereka, kemasyhuran militer klan Sun tidak mampu membendung hilangnya kekuasaan mereka."`

---

## 3. Aturan Teknis Wajib (Tag, Variabel, & Batas Panjang)

Dari hasil recon file `.bin` Attack on Titan 3 (`data1.arc` & `data4.arc`), semua teks UTF-8 memiliki tag mesin yang **HARAM diubah/dihapus**:

1. **Placeholder Kurung Kurawal `{{...}}`:**
   - Contoh: `{{d:0}}`, `{{02d:0}}`, `{{speaker:0}}`, `{{button:confirm}}`, `{{button:cancel}}`, `{{delimiter:0}}`, `{{chara_firstname:0}}`, `{{chara_familyname:0}}`, `{{hero_firstname:0}}`, `{{hero_familyname:0}}`.
   - **Aturan:** Pertahankan **persis karakter per karakter**, termasuk angka indeks `:0`, `:1`, `:2`.
2. **Tag Gender `<pronoun>laki|perempuan</pronoun>` (Terkonfirmasi dari `AOT3.exe` @ `0x14060ee10` & pembanding `JPN`/`SCH`):**
   - Contoh asli ENG: `"Like me, <pronoun>he's|she's</pronoun> unlucky enough..."`
   - **Aturan (Terverifikasi Fase 2):** Parser `<pronoun>` bersifat **opsional** — hanya dipanggil bila ada tag `<...>` pada string, dan versi resmi `JPN`/`SCH` sendiri tidak memakai `<pronoun>` sama sekali. Karena Bahasa Indonesia netral gender (`dia`/`ia`), **AMAN dan DISARANKAN ditulis sebagai teks biasa tanpa tag `<pronoun>`** agar kalimat mengalir natural. Gunakan `<pronoun>opsi_pria|opsi_wanita</pronoun>` *hanya* bila konteks kalimat benar-benar membutuhkan pembedaan gender.
3. **Baris Baru & Panjang Teks UI:**
   - Hormati `\n` yang sudah ada di teks dialog/UI agar tidak terpotong batas kotak teks.
   - Untuk label UI (`TitleMenuText`, `PauseMenuItemText`, `MenuNameText`), usahakan panjang karakter ≤ 125% dari teks Bahasa Inggris aslinya.

---

## 4. Anti-Pattern Terjemahan Mesin (WAJIB Dihindari)

| Terjemahan Kaku / MT (DILARANG) | Terjemahan Natural (TARGET) |
| :--- | :--- |
| `"Apakah Anda baik-baik saja?"` (ke teman sebaya) | `"Hei, kamu nggak apa-apa?"` |
| `"Aku tidak percaya ini!"` (kurang natural saat panik) | `"Gila, nggak mungkin..."` / `"Nggak percaya aku..."` |
| `"Mari kita pergi!"` (saat serbuan tempur) | `"Ayo maju!"` / `"Gas, kita berangkat!"` |
| `"Anda telah menerima item."` | `"Kamu mendapatkan item."` / `"Item diterima."` |
| `"Ini adalah akhir bagimu!"` | `"Tamat sudah riwayatmu!"` / `"Selesai sudah kau!"` |
| `"Mengerti, Pak!"` (prajurit ke komandan) | `"Siap, Komandan!"` / `"Siap, Kapten!"` |
| Menerjemahkan nama entitas (`Titan Kolosal`, `Dinding Maria`, `Trost` diubah) | **HARAM!** Ikuti `dnt_glossary.json` (`Colossal Titan`, `Wall Maria`, `Trost District`). |

---

## 5. Daftar Istilah Kunci *Attack on Titan 3* (OPSI B — Hybrid Anime Sub Indo, Disetujui)

Seluruh pemetaan berikut dikunci di `term_mapping.json` (selain daftar **DNT wajib English** di `dnt_glossary.json` yang mencakup Nama Karakter, Lokasi/Distrik/Wall, Jenis Titan, serta **VME / ODM Gear** dan **Thunder Spear**):

- `Survey Corps` / `Scout Regiment` → **Pasukan Pengintai** *(bentuk singkat: **Pengintai**)*
- `Garrison` / `Garrison Regiment` → **Pasukan Penjaga**
- `Military Police` / `Military Police Brigade` / `Military Police Regiment` → **Polisi Militer**
- `Cadet Corps` / `Training Corps` → **Korps Kadet**
- `Wings of Freedom` → **Sayap Kebebasan** *(sesuaikan konteks agar natural)*
- `VME` / `Vertical Maneuvering` / `ODM Gear` → **DNT (tetap English)**
- `Thunder Spear` → **DNT (tetap English)**
- `Nape` → **Tengkuk**
- `Flares` / `Smoke Signal` → **Suar Asap**
