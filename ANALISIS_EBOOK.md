# Analisis & Revisi E-Book Flutter Fundamental Untuk Pemula

Dokumen ini mencatat hasil audit dan perombakan menyeluruh repositori `ebook-flutter-permata` agar selaras 100% dengan standar buku ajar PERMATA ([`BUKU AJAR PHP PERMATA.pdf`](https://github.com/mas-alvin/ebook-php-permata)) sekaligus dirancang ramah bagi pelajar atau mahasiswa yang **belum pernah menyentuh pemrograman sama sekali**.

---

## 1. Masalah pada Draf Sebelumnya

1. **Struktur Proyek & Berkas Ganda Tidak Teratur:** Terdapat dua draf terpisah (`Buku_Lengkap_Belajar_Flutter.pdf` 82 hal. dan `Buku_Panduan_Flutter_Frontend.pdf` 36 hal.), banyak skrip pembangun tercampur di direktori akar, serta tautan gambar hardcoded ke direktori lama yang sudah tidak ada.
2. **Materi Terlalu Sulit bagi Pemula Nol Mutlak:** Kata pengantar versi lama mengharuskan pembaca sudah menguasai Dart OOP dan Null Safety terlebih dahulu, lalu langsung melompat ke kompilasi JIT/AOT dan Stream di bab-bab pembuka tanpa mengenalkan logika dasar komputer.
3. **Pelanggaran Format Template:**
   - Blok kode memakai kartu latar abu-abu dengan garis tebal `border-left` dan memunculkan karakter pemandu garis serta sisa Markdown mentah (`*open source*`, `*overflow*`, `*wrap*`).
   - Definisi masih memakai kalimat kaku `"[Istilah] adalah ..."` dan beberapa istilah dicetak tebal di tengah definisi.
4. **Ketidakcocokan Kode vs Screenshot:** Tangkapan layar preview sebelumnya (`generate_ui_previews.py`) merupakan perkiraan HTML manual yang isinya berbeda dari kode Widget di buku (misalnya `KartuProfil` menampilkan tombol dan angka statistik tambahan yang tidak ada di kode Dart-nya).

---

## 2. Perbaikan yang Telah Diterapkan

1. **Kurikulum Terstruktur 16 Bab untuk Pemula Nol:**
   - Memadukan seluruh topik utama ke satu kurikulum terpadu dari **Bab 1 (Kamus Awam & Mental Model Flutter)** dan **Bab 2 (Belajar Dart dari Nol: `main()`, Variabel, `if/else`, `for`, `List/Map`, `class`, & `Null Safety`)** sebelum melangkah ke instalasi Windows/Linux, VS Code, HP fisik, Widget, Layout, ListView/GridView, Material 3, Navigasi, `StatefulWidget`, Formulir & Validasi, REST API JSON, Animasi & Debugging, hingga **Proyek Akhir `CatatKu` & Build APK**.
2. **Penyelarasan Penuh ke Standar Template PHP PERMATA:**
   - Font dan ukuran teks `BAB X` dan judul bab disamakan persis (`Noto Serif`, `15.5pt`, tebal `700`), format cetak **A5**, *mirrored footer* (`FLUTTER FUNDAMENTAL UNTUK PEMULA`), Daftar Isi bertitik tersinkronisasi 100%, serta Penutup, Lampiran A–C, **Glosarium A–Z bergaya huruf abjad besar (`A`, `B`, `C`...)**, dan Indeks Topik Cepat.
   - Definisi subbab (`def_alinea`) menggunakan alinea tutur mentor bervariasi **tanpa cetak tebal** dan tanpa pola kaku kamus, dilengkapi tabel **Bedah Istilah &amp; Kodingannya yang Mana?** di setiap bab (Bab 2–16) agar pemula paham arti setiap istilah sekaligus baris kode nyatanya.
   - Blok kode Dart/YAML/JSON **tanpa kartu maupun `border-left`**, dilengkapi pewarnaan sintaks terang ala VS Code baik pada **PDF** maupun berkas **Word (`.docx`)**.
3. **Ilustrasi Analogi Bersih & Screenshot Asli 1:1 dalam Frame Smartphone:**
   - Menyertakan ilustrasi analogi visual yang bersih dan mudah ditangkap pemula (termasuk ilustrasi AI untuk Variabel/Fungsi, Percabangan/Perulangan, Pohon Widget, dan Analogi Kurir REST API JSON).
   - Menjalankan widget golden test nyata beresolusi potret mobile (`320x540`) di **Flutter SDK 3.50.1** melalui [`scripts/generate_screenshots.py`](scripts/generate_screenshots.py) lalu membingkainya ke dalam cangkang smartphone potret ramping (bezel, tombol samping, kamera notch/status bar, dan home indicator bar) agar 100% menyerupai layar ponsel sungguhan serta akurat 1:1 dengan kode.
4. **Keluaran Ganda di `result/`:**
   - Menyimpan hasil akhir di `result/BUKU AJAR FLUTTER PERMATA.pdf` serta versi Word siap sunting `result/BUKU AJAR FLUTTER PERMATA.docx` melalui [`scripts/export_docx.py`](scripts/export_docx.py).
