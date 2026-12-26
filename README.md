# E-Book: Flutter Fundamental Untuk Pemula (PERMATA)

Repositori resmi materi ajar **Flutter Fundamental Untuk Pemula** untuk keluarga besar **PERMATA (Persatuan Mahasiswa Teknik Informatika)**. Dirancang khusus bagi pelajar dan mahasiswa yang memulai dari **nol mutlak tanpa latar belakang pemrograman**, mengikuti standar desain A5 seri PERMATA (`BUKU AJAR PHP PERMATA.pdf`): definisi alinea luwes tanpa cetak tebal, blok kode berwarna terang ala VS Code tanpa bingkai *card*, ilustrasi analogi visual bersih, serta screenshot UI yang dirender **langsung oleh Flutter 3.50.1** dari kode asli di buku.

## Struktur Direktori

- `result/BUKU AJAR FLUTTER PERMATA.pdf` — E-book final berformat A5 lengkap (Bab 1–16, Penutup, Lampiran A–C, Glosarium abjad besar A–Z, dan Indeks Topik Cepat) dengan Daftar Isi tersinkronisasi 100%.
- `result/BUKU AJAR FLUTTER PERMATA.docx` — Versi Microsoft Word yang disusun sinkron agar mudah disunting ulang (mempertahankan gaya heading, tabel, gambar tertanam, serta kode berwarna tanpa kartu).
- `src/` — Kode sumber HTML/CSS dan modul konten (`style.css`, `helpers.py`, `content_part1.py` s.d. `content_part3.py`).
- `assets/original/` — Sampul resmi, bingkai `chapter_box.png`, diagram arsitektur, serta screenshot VS Code & `flutter doctor`.
- `assets/illustrations/` — Kumpulan ilustrasi analogi visual (konsep dasar Dart, Widget Tree, Layout, State, REST API JSON, hingga Responsif).
- `assets/screenshots/` — 13 tangkapan layar UI nyata hasil render golden test **Flutter 3.50.1** dari kode Dart di dalam buku.
- `scripts/` — Skrip otomatisasi `generate_screenshots.py`, `build_book.py`, dan `export_docx.py`.
- `ANALISIS_EBOOK.md` — Ringkasan hasil audit dan pembaruan struktur buku.

## Cara Membangun Ulang PDF & Word (`.docx`)

Prasyarat: Python 3 + Pillow + `python-docx` + `lxml`, `pdftotext` (`poppler-utils`), Google Chrome, dan Flutter SDK (untuk merender ulang screenshot asli).

```bash
rtk python3 scripts/generate_screenshots.py
rtk python3 scripts/build_book.py
rtk python3 scripts/export_docx.py
```
