# PANDUAN BUKU & KURIKULUM MAGANG FRONT-END FLUTTER
**Mobile Engineering Guild – Front-End Excellence Center & PERMATA**

Selamat datang di repositori resmi naskah buku panduan dan kurikulum pembinaan Front-End Mobile Engineering dengan Flutter! Buku ini disusun khusus untuk membimbing rekan-rekan mahasiswa dan peserta program magang (*intern*) dari nol hingga menguasai tata letak antarmuka (*UI/UX*) mobile berstandar industri komersial.

Naskah buku ini telah dikonversi dan disesuaikan 100% mengikuti standar tata letak buku cetak A5 percetakan komersial (mengacu pada acuan tata letak `template.pdf`).

---

## 📁 Berkas Utama dalam Repositori

1. **[Buku_Panduan_Flutter_Frontend.pdf](file:///home/dev-alvin/PROJECTS/MOBILE/buku%20flutter/Buku_Panduan_Flutter_Frontend.pdf)**  
   **Buku Utama Format PDF Standar A5 Siap Cetak & Baca (51 Halaman A5, 5.7 MB)**  
   - **Ukuran & Tipografi:** Format presisi A5 (148 x 210 mm), font *Liberation Serif* (10.5pt, line-height 1.45, text-align justify, indentasi paragraf 1.8em).
   - **Sampul Buku:** Menggunakan cover asli resmi rancangan PERMATA (*"FLUTTER FUNDAMENTAL UNTUK PEMULA: Menguasai Seni Menata Layout & Frontend Mobile dari Nol"*, Penulis: Alfiansyah).
   - **Kotak Bab (Chapter Box):** Menggunakan grafis folder box resmi berlatar putih dengan label "BAB X" dan judul bab elegan di sampingnya.
   - **Struktur Bab:** Langsung dimulai dari **BAB 1** (Dilarang ada Bab 0). Seluruh panduan spesifikasi perangkat, instalasi Linux/Windows, hingga konfigurasi VS Code diintegrasikan secara komprehensif ke dalam Bab 1.
   - **Daftar Isi Interaktif (Clickable Hyperlinks):** Setiap bab dan subbab di Daftar Isi dapat diklik langsung di pembaca PDF untuk melompat seketika ke halaman tujuan.
   - **Penomoran Sejajar & Bebas Tabulasi:** Seluruh penomoran (*numbered lists*) disusun tegak sejajar vertikal tanpa tabulasi alinea pada angka nomor (`text-indent: 0 !important`), dengan perataan gantung (*hanging indent*) yang rapi.
   - **Konfigurasi VS Code & Terminal Mobile:** Memuat panduan konfigurasi lengkap ekstensi, garis pemandu pohon widget horisontal & vertikal (`dart.previewFlutterUiGuides`), label kurung penutup (`dart.closingLabels`), garis warna pasangan kurung (`bracketPairs`), garis penggaris batas kolom (`editor.rulers`), garis terminal, shortcut Hot Reload (`r`, `R`, `p`, `o`, `q`), serta blok `settings.json` siap pakai.
   - **Infografis AI:** 11 ilustrasi infografis konsep mobile beresolusi tinggi dengan caption standar cetak (*GAMBAR : [Deskripsi Singkat]*).

2. **[BUKU_PANDUAN_FLUTTER_FRONTEND.md](file:///home/dev-alvin/PROJECTS/MOBILE/buku%20flutter/BUKU_PANDUAN_FLUTTER_FRONTEND.md)**  
   Naskah sumber lengkap dalam format Markdown standar untuk dokumentasi dan peninjauan cepat (*quick review*).

3. **[MOU_PEMBELAJARAN_MAGANG_FLUTTER.md](file:///home/dev-alvin/PROJECTS/MOBILE/buku%20flutter/MOU_PEMBELAJARAN_MAGANG_FLUTTER.md)**  
   *Memorandum of Understanding (MoU)* & Kontrak Belajar resmi magang 8 pekan antara Lead Software Engineer (Mentor) dan Alfiansyah (Intern).

4. **[Buku_Panduan_Flutter_Frontend.html](file:///home/dev-alvin/PROJECTS/MOBILE/buku%20flutter/Buku_Panduan_Flutter_Frontend.html)**  
   Berkas HTML cetak semantik standar CSS Paged Media `@page` yang dioptimalkan untuk rendering presisi via Google Chrome Headless.

5. **[compile_template_book.py](file:///home/dev-alvin/PROJECTS/MOBILE/buku%20flutter/compile_template_book.py)**  
   Mesin kompilasi otomatis berbasis Python (Two-Pass Pagination Compiler) yang secara dinamis mendeteksi halaman nyata setiap bab/subbab dari berkas PDF, menyelaraskan angka Daftar Isi hingga 100% akurat, dan merender ulang PDF A5 secara mandiri.

---

## 🖨️ Cara Menjalankan Mesin Kompilasi PDF

Untuk melakukan kompilasi ulang berkas PDF dan menyelaraskan nomor halaman Daftar Isi kapan saja:

```bash
python3 compile_template_book.py
```

Skrip ini akan mengeksekusi tahapan:
1. Menghasilkan naskah HTML standar A5.
2. Melakukan kompilasi PDF Pass-1 menggunakan Google Chrome Headless engine.
3. Memindai posisi halaman nyata seluruh 55 target bab dan subbab dengan `pdftotext`.
4. Menyinkronkan titik-titik dan angka halaman di Daftar Isi HTML.
5. Melakukan kompilasi PDF Pass-2 dengan akurasi penomoran 100%.
6. Memperbarui dokumen `BUKU_PANDUAN_FLUTTER_FRONTEND.md`.

---

## 📱 Panduan Menjalankan Contoh Kode Latihan

Setiap studi kasus dan misi koding di dalam buku bersifat mandiri (*single-file ready*). Anda cukup:
1. Membuat proyek baru:
   ```bash
   flutter create coba_flutter
   cd coba_flutter
   ```
2. Membuka proyek di VS Code (`code .`).
3. Menempelkan kode studi kasus ke berkas `lib/main.dart`.
4. Menjalankan di terminal terintegrasi (`Ctrl + \``) dengan:
   ```bash
   flutter run
   ```
5. Manfaatkan penekanan tombol `r` untuk *Hot Reload* kilat atau `p` untuk memunculkan *Debug Paint Layout* langsung di layar ponsel Anda!
