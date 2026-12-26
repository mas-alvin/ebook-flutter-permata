#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Master Compiler Buku Lengkap: BELAJAR FLUTTER DARI NOL
Berdasarkan outline_buku_flutter.md (33 Bab + 5 Lampiran)
Format Standar Buku A5 (148 x 210 mm) Persis template.pdf
"""

import os
import sys
import subprocess
import re

# Tambahkan direktori kerja ke path python
WORKSPACE = "/home/dev-alvin/PROJECTS/MOBILE/buku flutter"
sys.path.insert(0, WORKSPACE)

from book_generator.styles import BOOK_CSS
from book_generator.frontmatter import generate_frontmatter
from book_generator.part1_intro import generate_part1
from book_generator.part2_env import generate_part2
from book_generator.part3_foundations import generate_part3
from book_generator.part4_state_data import generate_part4
from book_generator.part5_advanced import generate_part5
from book_generator.part6_release import generate_part6
from book_generator.part7_projects import generate_part7
from book_generator.appendices import generate_appendices

HTML_OUTPUT = os.path.join(WORKSPACE, "Buku_Lengkap_Belajar_Flutter.html")
PDF_OUTPUT = os.path.join(WORKSPACE, "Buku_Lengkap_Belajar_Flutter.pdf")
MD_OUTPUT = os.path.join(WORKSPACE, "BUKU_LENGKAP_BELAJAR_FLUTTER.md")

def assemble_book_html():
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>BELAJAR FLUTTER DARI NOL - ALFIANSYAH</title>
<style>
{BOOK_CSS}
</style>
</head>
<body>

{generate_frontmatter()}

{generate_part1()}

{generate_part2()}

{generate_part3()}

{generate_part4()}

{generate_part5()}

{generate_part6()}

{generate_part7()}

{generate_appendices()}

</body>
</html>
"""
    return html

def get_pdf_page_count(pdf_path):
    res = subprocess.run(["pdfinfo", pdf_path], stdout=subprocess.PIPE, text=True, check=True)
    m = re.search(r"Pages:\s+(\d+)", res.stdout)
    return int(m.group(1)) if m else 50

def detect_all_heading_pages(pdf_path):
    # Pola pencarian untuk seluruh 33 Bab, Subbab, dan 5 Lampiran
    page_patterns = []

    # Bab 1 - 33
    for b in range(1, 34):
        page_patterns.append((f"bab{b}", rf"\bBAB\s+{b}\b"))

    # Lampiran A - E
    for l_char in ["a", "b", "c", "d", "e"]:
        page_patterns.append((f"lamp_{l_char}", rf"\bLAMPIRAN\s+{l_char.upper()}\b"))

    # Subbab Pilihan Utama
    subbabs = [
        ("sub1_1", "1.1 Apa Itu Flutter"),
        ("sub1_2", "1.2 Sejarah Singkat"),
        ("sub1_3", "1.3 Konsep Cross-Platform"),
        ("sub1_4", "1.4 Hubungan Erat Flutter"),
        ("sub1_5", "1.5 Perbandingan: React Native"),
        ("sub1_6", "1.6 Arsitektur"),
        ("sub2_1", "2.1 Ulasan Singkat Sintaks"),
        ("sub2_2", "2.2 Null Safety Modern"),
        ("sub2_3", "2.3 Asynchronous Programming"),
        ("sub2_4", "2.4 Stream dan StreamController"),
        ("sub2_5", "2.5 OOP: Class, Abstract"),
        ("sub2_6", "2.6 Generic dan Higher-Order"),
        ("sub2_7", "2.7 Konstruktor const"),
        ("sub2_8", "2.8 Latihan: Operasi"),
        ("sub3_1", "3.1 Spesifikasi Perangkat Keras"),
        ("sub3_2", "3.2 Persyaratan Sistem Windows"),
        ("sub3_3", "3.3 Persyaratan Sistem Linux"),
        ("sub3_4", "3.4 Gambaran Perangkat Lunak"),
        ("sub3_5", "3.5 Daftar Periksa"),
        ("sub4_1", "4.1 Mengaktifkan Developer Mode"),
        ("sub4_2", "4.2 Memasang Git for Windows"),
        ("sub4_3", "4.3 Mengunduh SDK"),
        ("sub4_4", "4.4 Menambahkan flutter ke Environment"),
        ("sub4_5", "4.5 Android Studio, SDK"),
        ("sub4_6", "4.6 VS Code, Ekstensi"),
        ("sub4_7", "4.7 Evaluasi flutter doctor"),
        ("sub5_1", "5.1 Persiapan Distribusi"),
        ("sub5_2", "5.2 Memasang Flutter SDK"),
        ("sub5_3", "5.3 Android Studio, SDK"),
        ("sub5_4", "5.4 Dependensi Desktop Linux"),
        ("sub5_5", "5.5 Konfigurasi Editor"),
        ("sub6_1", "6.1 USB Debugging"),
        ("sub6_2", "6.2 Deteksi Perangkat"),
        ("sub6_3", "6.3 Konfigurasi VS Code"),
        ("sub6_4", "6.4 Android Studio sebagai Editor"),
        ("sub7_1", "7.1 Analisa Hasil Diagnosis"),
        ("sub7_2", "7.2 Error Umum Instalasi"),
        ("sub7_3", "7.3 Kanal Komunitas"),
        ("sub8_1", "8.1 Inisialisasi Proyek"),
        ("sub8_2", "8.2 Struktur Folder"),
        ("sub8_3", "8.3 Hot Reload vs Hot Restart"),
        ("sub8_4", "8.4 Mode Debug, Profile"),
        ("sub9_1", "9.1 \"Everything is a Widget\""),
        ("sub9_2", "9.2 StatelessWidget vs StatefulWidget"),
        ("sub9_3", "9.3 BuildContext dan Pohon"),
        ("sub9_4", "9.4 Widget, Element"),
        ("sub9_5", "9.5 Latihan: Merakit Widget"),
        ("sub10_1", "10.1 Container, Padding"),
        ("sub10_2", "10.2 Row, Column"),
        ("sub10_3", "10.3 Expanded, Flexible"),
        ("sub10_4", "10.4 Stack dan Positioned"),
        ("sub10_5", "10.5 Menjinakkan Error RenderFlex"),
        ("sub10_6", "10.6 Latihan: Membangun Kartu Profil"),
        ("sub11_1", "11.1 Text, TextStyle"),
        ("sub11_2", "11.2 Image Aset Lokal"),
        ("sub11_3", "11.3 Icon, IconButton"),
        ("sub11_4", "11.4 TextField dan TextEditingController"),
        ("sub11_5", "11.5 Virtualisasi: ListView.builder"),
        ("sub11_6", "11.6 Card, ListTile"),
        ("sub12_1", "12.1 Pengenalan Material Design 3"),
        ("sub12_2", "12.2 ThemeData, ColorScheme"),
        ("sub12_3", "12.3 Mode Terang dan Mode Gelap"),
        ("sub12_4", "12.4 Mengakses Tema"),
        ("sub13_1", "13.1 Navigator 1.0"),
        ("sub13_2", "13.2 Named Routes"),
        ("sub13_3", "13.3 Mengirim dan Mengembalikan"),
        ("sub13_4", "13.4 Navigasi Deklaratif Modern"),
        ("sub14_1", "14.1 Konsep State"),
        ("sub14_2", "14.2 setState() dan Batasannya"),
        ("sub14_3", "14.3 Siklus Hidup State"),
        ("sub14_4", "14.4 Latihan: To-Do List"),
        ("sub15_1", "15.1 Mengatasi Masalah Prop Drilling"),
        ("sub15_2", "15.2 Provider dan ChangeNotifier"),
        ("sub15_3", "15.3 Pengenalan Riverpod"),
        ("sub15_4", "15.4 Arsitektur BLoC"),
        ("sub15_5", "15.5 Matriks Pemilihan"),
        ("sub16_1", "16.1 Form dan GlobalKey"),
        ("sub16_2", "16.2 Logika Validator"),
        ("sub16_3", "16.3 Keyboard Type"),
        ("sub17_1", "17.1 FutureBuilder"),
        ("sub17_2", "17.2 StreamBuilder"),
        ("sub17_3", "17.3 Safeguard mounted"),
        ("sub18_1", "18.1 Konsep HTTP Client"),
        ("sub18_2", "18.2 Paket http dan dio"),
        ("sub18_3", "18.3 Serialisasi JSON"),
        ("sub18_4", "18.4 Menangani Timeout"),
        ("sub19_1", "19.1 shared_preferences"),
        ("sub19_2", "19.2 sqflite untuk Database"),
        ("sub19_3", "19.3 Hive dan NoSQL"),
        ("sub19_4", "19.4 Akses Path Berkas"),
        ("sub20_1", "20.1 Kriteria Pemilihan Paket"),
        ("sub20_2", "20.2 Menambah Dependensi"),
        ("sub20_3", "20.3 Mengatasi Konflik Versi"),
        ("sub21_1", "21.1 Animasi Implisit"),
        ("sub21_2", "21.2 AnimationController"),
        ("sub21_3", "21.3 Hero Animation"),
        ("sub22_1", "22.1 GestureDetector vs InkWell"),
        ("sub22_2", "22.2 Dismissible"),
        ("sub22_3", "22.3 RefreshIndicator"),
        ("sub23_1", "23.1 Menggambar di Kanvas"),
        ("sub23_2", "23.2 Studi Kasus: Diagram Donat"),
        ("sub24_1", "24.1 Izin Aplikasi"),
        ("sub24_2", "24.2 Kamera & Galeri"),
        ("sub24_3", "24.3 Geolocation"),
        ("sub24_4", "24.4 Platform Channels"),
        ("sub25_1", "25.1 Setup Proyek Firebase"),
        ("sub25_2", "25.2 Firebase Authentication"),
        ("sub25_3", "25.3 Cloud Firestore"),
        ("sub25_4", "25.4 Push Notification"),
        ("sub26_1", "26.1 Multi-Bahasa"),
        ("sub26_2", "26.2 Aksesibilitas Screen Reader"),
        ("sub27_1", "27.1 Piramida Pengujian"),
        ("sub27_2", "27.2 Unit Testing"),
        ("sub27_3", "27.3 Widget Testing"),
        ("sub27_4", "27.4 Integration Testing"),
        ("sub28_1", "28.1 Flutter DevTools"),
        ("sub28_2", "28.2 Strategi Optimasi"),
        ("sub28_3", "28.3 Debugging Breakpoints"),
        ("sub29_1", "29.1 Memisahkan Dev, Staging"),
        ("sub29_2", "29.2 Konfigurasi Flavor"),
        ("sub29_3", "29.3 Mengamankan Kunci API"),
        ("sub30_1", "30.1 Konfigurasi ApplicationId"),
        ("sub30_2", "30.2 Pembuatan Keystore"),
        ("sub30_3", "30.3 Ikon Peluncur"),
        ("sub31_1", "31.1 Build APK Split-ABI"),
        ("sub31_2", "31.2 Prosedur Rilis"),
        ("sub31_3", "31.3 Catatan Ekosistem iOS"),
        ("sub31_4", "31.4 Otomatisasi CI/CD"),
        ("sub32_1", "32.1 Proyek 1: To-Do App"),
        ("sub32_2", "32.2 Proyek 2: Daily Journal"),
        ("sub32_3", "32.3 Proyek 3: CuacaKu"),
        ("sub32_4", "32.4 Proyek 4: Katalog Kuliner"),
        ("sub32_5", "32.5 Proyek 5: Flash Quiz"),
        ("sub33_1", "33.1 Fondasi Clean Architecture"),
        ("sub33_2", "33.2 Menyusun Portofolio Mobile"),
        ("sub33_3", "33.3 Roadmap Karir & Komunitas"),
    ]
    page_patterns.extend(subbabs)

    total_pages = get_pdf_page_count(pdf_path)
    pages_text = {}
    for p in range(1, total_pages + 1):
        r = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), pdf_path, "-"], stdout=subprocess.PIPE, text=True)
        pages_text[p] = r.stdout

    # Deteksi halaman awal konten (setelah Daftar Isi selesai)
    content_start_page = 8
    for p in range(1, total_pages + 1):
        txt = pages_text[p]
        if "selamat datang di pos awal perjalanan" in txt.lower() or "selamat datang di bab pembuka perjalanan" in txt.lower() or ("bab 1" in txt and "Mengenal Flutter" in txt and p > 5):
            content_start_page = p
            break

    results = {}
    for tag, pattern in page_patterns:
        for p in range(content_start_page, total_pages + 1):
            txt = pages_text[p]
            if tag.startswith("bab") or tag.startswith("lamp_"):
                if re.search(pattern, txt, re.IGNORECASE):
                    results[tag] = p
                    break
            else:
                if pattern.lower() in txt.lower():
                    results[tag] = p
                    break
    return results

def update_toc_pages(html, page_map):
    for tag, page in page_map.items():
        # placeholder {p_tag}
        html = html.replace(f"{{p_{tag}}}", str(page))
    return html

def compile_chrome(html_path, pdf_path):
    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    subprocess.run(cmd, check=True)

def generate_markdown_version(page_map):
    md = f"""# BELAJAR FLUTTER DARI NOL
### Panduan Membangun Aplikasi Mobile untuk Pemula yang Sudah Mengenal Dart

![Sampul Buku](assets/images/book_cover.jpg)

---

## INFORMASI PENERBITAN
- **Judul Buku:** Belajar Flutter dari Nol: Panduan Membangun Aplikasi Mobile untuk Pemula yang Sudah Mengenal Dart
- **Penulis:** Alfiansyah
- **Penyunting:** Tim Review Mobile Engineering Guild
- **Desainer Sampul:** Tim Desain PERMATA
- **Penata Letak:** Mobile Front-End Editorial Guild
- **Format:** Standar Buku A5 (148 x 210 mm)
- **Edisi:** 2026 (Flutter 3.x+ / Impeller Engine Ready)

---

## KETENTUAN HAK CIPTA (Halaman 3)
Sanksi Pelanggaran Undang-Undang Republik Indonesia Nomor 28 Tahun 2014 tentang Hak Cipta Pasal 113:
1. Pelanggaran hak ekonomi penggunaan komersial dipidana penjara paling lama 1 tahun / denda hingga Rp 100.000.000,00.
2. Penggandaan / pengedaran tanpa hak dipidana penjara paling lama 3 tahun / denda hingga Rp 500.000.000,00.
3. Pembajakan komersial dipidana penjara paling lama 4 tahun / denda hingga Rp 1.000.000.000,00.

---

## KATA PENGANTAR (Halaman 4)
Buku ini ditujukan untuk mahasiswa atau pemula yang sudah memiliki fondasi pemrograman Dart, tetapi belum pernah menggunakan Flutter. Pembaca diharapkan sudah memahami variabel, fungsi, class, dan konsep dasar null safety. Setelah menyelesaikan buku ini, pembaca diharapkan mampu memasang lingkungan pengembangan di Windows maupun Linux, membangun antarmuka aplikasi, mengelola state, mengambil data dari internet, menyimpan data secara lokal, serta merilis aplikasi ke perangkat Android.

---

## DAFTAR ISI INTERAKTIF
- **Bab 1: Mengenal Flutter** (Hal. {page_map.get('bab1', 10)})
- **Bab 2: Dart yang Perlu Dikuasai Sebelum Flutter** (Hal. {page_map.get('bab2', 14)})
- **Bab 3: Persyaratan Sistem** (Hal. {page_map.get('bab3', 19)})
- **Bab 4: Instalasi di Windows** (Hal. {page_map.get('bab4', 21)})
- **Bab 5: Instalasi di Linux** (Hal. {page_map.get('bab5', 23)})
- **Bab 6: Menyiapkan Perangkat Fisik dan Editor** (Hal. {page_map.get('bab6', 25)})
- **Bab 7: Verifikasi dan Pemecahan Masalah** (Hal. {page_map.get('bab7', 27)})
- **Bab 8: Proyek Pertama** (Hal. {page_map.get('bab8', 29)})
- **Bab 9: Konsep Widget** (Hal. {page_map.get('bab9', 31)})
- **Bab 10: Layout Dasar** (Hal. {page_map.get('bab10', 33)})
- **Bab 11: Widget Umum** (Hal. {page_map.get('bab11', 36)})
- **Bab 12: Theming dan Material Design** (Hal. {page_map.get('bab12', 38)})
- **Bab 13: Navigasi** (Hal. {page_map.get('bab13', 40)})
- **Bab 14: State Lokal** (Hal. {page_map.get('bab14', 42)})
- **Bab 15: State Global dan Pola Arsitektur** (Hal. {page_map.get('bab15', 45)})
- **Bab 16: Formulir dan Validasi** (Hal. {page_map.get('bab16', 47)})
- **Bab 17: Operasi Asynchronous di UI** (Hal. {page_map.get('bab17', 49)})
- **Bab 18: Jaringan dan REST API** (Hal. {page_map.get('bab18', 50)})
- **Bab 19: Penyimpanan Lokal** (Hal. {page_map.get('bab19', 52)})
- **Bab 20: Packages dan Pub.dev** (Hal. {page_map.get('bab20', 53)})
- **Bab 21: Animasi** (Hal. {page_map.get('bab21', 55)})
- **Bab 22: Gesture dan Interaksi** (Hal. {page_map.get('bab22', 57)})
- **Bab 23: Custom Painting** (Hal. {page_map.get('bab23', 58)})
- **Bab 24: Integrasi Fitur Perangkat** (Hal. {page_map.get('bab24', 59)})
- **Bab 25: Firebase** (Hal. {page_map.get('bab25', 60)})
- **Bab 26: Internasionalisasi dan Aksesibilitas** (Hal. {page_map.get('bab26', 61)})
- **Bab 27: Pengujian (Testing)** (Hal. {page_map.get('bab27', 62)})
- **Bab 28: Performa dan Debugging** (Hal. {page_map.get('bab28', 64)})
- **Bab 29: Konfigurasi Lingkungan dan Flavor** (Hal. {page_map.get('bab29', 65)})
- **Bab 30: Persiapan Rilis Android** (Hal. {page_map.get('bab30', 66)})
- **Bab 31: Membangun dan Mendistribusikan Aplikasi** (Hal. {page_map.get('bab31', 68)})
- **Bab 32: Proyek Mini Terapan** (Hal. {page_map.get('bab32', 70)})
- **Bab 33: Menuju Level Berikutnya** (Hal. {page_map.get('bab33', 71)})

### Lampiran
- **Lampiran A: Glosarium Istilah Flutter & Dart** (Hal. {page_map.get('lamp_a', 73)})
- **Lampiran B: Cheat Sheet Perintah Terminal** (Hal. {page_map.get('lamp_b', 74)})
- **Lampiran C: Katalog Widget Esensial** (Hal. {page_map.get('lamp_c', 75)})
- **Lampiran D: Diagnosis Common Errors & Solusi** (Hal. {page_map.get('lamp_d', 76)})
- **Lampiran E: Sumber Belajar & Dokumentasi** (Hal. {page_map.get('lamp_e', 77)})

---

*Catatan: Seluruh naskah lengkap telah dikompilasi ke dalam format PDF standar A5 di berkas [Buku_Lengkap_Belajar_Flutter.pdf](Buku_Lengkap_Belajar_Flutter.pdf).*
"""
    return md

def main():
    print("[1/4] Merakit naskah HTML komprehensif 33 Bab + 5 Lampiran...")
    html_raw = assemble_book_html()
    with open(HTML_OUTPUT, "w", encoding="utf-8") as f:
        f.write(html_raw)
    print(f"      Tersimpan: {HTML_OUTPUT} ({len(html_raw)} karakter)")

    print("[2/4] Kompilasi Pass-1: Menghasilkan PDF awal...")
    compile_chrome(HTML_OUTPUT, PDF_OUTPUT)
    p1_size = os.path.getsize(PDF_OUTPUT)
    print(f"      Pass-1 Berhasil: {PDF_OUTPUT} ({p1_size // 1024} KB)")

    print("[3/4] Deteksi Halaman Nyata Seluruh Bab & Sinkronisasi Daftar Isi (Pass-2)...")
    detected = detect_all_heading_pages(PDF_OUTPUT)
    print(f"      Terdeteksi {len(detected)} target navigasi.")

    html_final = update_toc_pages(html_raw, detected)
    with open(HTML_OUTPUT, "w", encoding="utf-8") as f:
        f.write(html_final)

    print("      Mengompilasi Ulang Pass-2 dengan Nomor Halaman Presisi...")
    compile_chrome(HTML_OUTPUT, PDF_OUTPUT)
    final_size = os.path.getsize(PDF_OUTPUT)
    total_pages = get_pdf_page_count(PDF_OUTPUT)
    print(f"      PDF Final Siap: {PDF_OUTPUT} ({final_size // 1024} KB, Total {total_pages} Halaman A5)")

    print("[4/4] Memperbarui BUKU_LENGKAP_BELAJAR_FLUTTER.md...")
    md_content = generate_markdown_version(detected)
    with open(MD_OUTPUT, "w", encoding="utf-8") as f:
        f.write(md_content)

    print("Selesai! Buku lengkap Belajar Flutter dari Nol siap digunakan.")

if __name__ == "__main__":
    main()
