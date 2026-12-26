#!/usr/bin/env python3
"""
Two-pass HTML/CSS -> Headless Chrome A5 PDF builder for BUKU AJAR FLUTTER PERMATA.
Outputs final synchronized PDF cleanly to result/BUKU AJAR FLUTTER PERMATA.pdf.
"""

import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from content_part1 import build_front_matter  # noqa: E402
from content_part2 import build_bab_6_to_11  # noqa: E402
from content_part3 import build_bab_12_to_end  # noqa: E402


def assemble_html(toc_pages: dict[str, str] | None = None) -> str:
    body = "\n".join([
        build_front_matter(toc_pages),
        build_bab_6_to_11(),
        build_bab_12_to_end(),
    ])
    html_doc = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <title>Flutter Fundamental Untuk Pemula - PERMATA</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
{body}
</body>
</html>
"""
    out_html = os.path.join(ROOT, "src", "book.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html_doc)
    return out_html


def chrome_print_pdf(html_path: str, pdf_path: str):
    cmd = [
        "google-chrome",
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, capture_output=True)


def extract_pages_text(pdf_path: str) -> list[str]:
    res = subprocess.run(
        ["pdftotext", pdf_path, "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    pages = res.stdout.split("\x0c")
    if pages and not pages[-1].strip():
        pages.pop()
    return [re.sub(r"\s+", " ", p).strip() for p in pages]


TOC_MARKERS = [
    ("hak-cipta", "KETENTUAN HAK CIPTA"),
    ("kata-pengantar", "KATA PENGANTAR"),
    ("daftar-isi", "DAFTAR ISI Contents"),

    ("bab-1", "BAB 1 Mengenal Dunia Aplikasi Mobile & Keajaiban Flutter"),
    ("sec-1-1", "1.1 Mengapa Aplikasi HP Dibangun Berbeda & Apa Itu Flutter?"),
    ("sec-1-2", "1.2 Kamus Istilah Dasar Aplikasi Mobile untuk Pemula Nol"),
    ("sec-1-3", "1.3 Mengenal Bahasa Dart & Cara Kerja Hot Reload vs Rilis Cepat"),
    ("sec-1-4", "1.4 Mengenal Arsitektur Flutter (Framework, Engine, & Embedder)"),
    ("ringkasan-1", "Ringkasan Bab 1"),
    ("latihan-1", "Latihan & Mini Project"),

    ("bab-2", "BAB 2 Belajar Dasar Pemrograman Dart dari Nol Mutlak"),
    ("sec-2-1", "2.1 Program Pertama: Memahami main() dan Perintah print()"),
    ("sec-2-2", "2.2 Variabel (Kotak Data) & Tipe Data Dasar (String, int, bool)"),
    ("sec-2-3", "2.3 Logika Keputusan (if / else) & Perulangan (for)"),
    ("sec-2-4", "2.4 Mengolah Daftar Data (List, Map) & Membuat Fungsi"),
    ("sec-2-5", "2.5 Mengenal Class (Cetakan Kue), Objek, & Null Safety (? / ??)"),
    ("ringkasan-2", "Ringkasan Bab 2"),
    ("latihan-2", "Latihan & Mini Project"),

    ("bab-3", "BAB 3 Persiapan Laptop & Instalasi Flutter Step-by-Step"),
    ("sec-3-1", "3.1 Memeriksa Spesifikasi Laptop (RAM, SSD, & Virtualisasi)"),
    ("sec-3-2", "3.2 Instalasi di Windows: Git, Ekstrak C:\\src\\flutter, & PATH"),
    ("sec-3-3", "3.3 Instalasi Flutter di Linux & Akselerasi KVM Emulator"),
    ("sec-3-4", "3.4 Membaca Hasil Pemeriksaan Kesehatan via flutter doctor"),
    ("ringkasan-3", "Ringkasan Bab 3"),
    ("latihan-3", "Latihan & Mini Project"),

    ("bab-4", "BAB 4 Mengatur VS Code, Emulator, & Menghubungkan HP Asli"),
    ("sec-4-1", "4.1 Memasang Extension Wajib Flutter & Dart di VS Code"),
    ("sec-4-2", "4.2 Mengaktifkan Garis Pemandu Widget (UI Guides) & settings.json"),
    ("sec-4-3", "4.3 Menghubungkan Ponsel Android Sendiri (USB Debugging)"),
    ("sec-4-4", "4.4 Menyiapkan Android Emulator & Memilih Perangkat Target"),
    ("ringkasan-4", "Ringkasan Bab 4"),
    ("latihan-4", "Latihan & Mini Project"),

    ("bab-5", "BAB 5 Proyek Flutter Pertamaku & Anatomi Folder Proyek"),
    ("sec-5-1", "5.1 Membuat Proyek Perdana dengan flutter create & flutter run"),
    ("sec-5-2", "5.2 Peta Folder Proyek: lib/main.dart, pubspec.yaml, & Lainnya"),
    ("sec-5-3", "5.3 Perbedaan Hot Reload (r), Hot Restart (R), dan Stop (q)"),
    ("sec-5-4", '5.4 Praktik Kilat: Menulis Aplikasi Pertamaku "Halo, Permata!"'),
    ("ringkasan-5", "Ringkasan Bab 5"),
    ("latihan-5", "Latihan & Mini Project"),

    ("bab-6", "BAB 6 Memahami Widget: Balok Lego Penyusun Layar Flutter"),
    ("sec-6-1", '6.1 Filosofi "Semua Adalah Widget" & Membaca Pohon Widget'),
    ("sec-6-2", "6.2 Rangka Utama Satu Layar: MaterialApp & Scaffold"),
    ("sec-6-3", "6.3 Widget Tampilan Tetap (StatelessWidget) & Cara Memecah Komponen"),
    ("sec-6-4", "6.4 Mengenal BuildContext & Kata Kunci const Agar Aplikasi Ringan"),
    ("ringkasan-6", "Ringkasan Bab 6"),
    ("latihan-6", "Latihan & Mini Project"),

    ("bab-7", "BAB 7 Tata Letak Dasar (Container, Row, Column, & Stack)"),
    ("sec-7-1", "7.1 Mengatur Kotak, Garis, Padding, & Margin dengan Container"),
    ("sec-7-2", "7.2 Menjajarkan Elemen Mendatar (Row) & Menurun (Column)"),
    ("sec-7-3", "7.3 Membagi Ruang Proporsional dengan Expanded, Flexible, & Spacer"),
    ("sec-7-4", "7.4 Menumpuk Elemen Berlapis Memakai Stack & Positioned"),
    ("sec-7-5", "7.5 Mengatasi Error Klasik Garis Belang Kuning-Hitam (Overflow)"),
    ("ringkasan-7", "Ringkasan Bab 7"),
    ("latihan-7", "Latihan & Mini Project"),

    ("bab-8", "BAB 8 Widget Inti Antarmuka: Teks, Gambar, Ikon, & Tombol"),
    ("sec-8-1", "8.1 Menata Huruf Rapi Memakai Text & TextStyle"),
    ("sec-8-2", "8.2 Menampilkan Ikon & Foto Lokal dengan Pengaturan pubspec.yaml"),
    ("sec-8-3", "8.3 Ragam Tombol Aksi: ElevatedButton, OutlinedButton, & TextButton"),
    ("sec-8-4", "8.4 Studi Kasus Lengkap: Merakit KartuIdentitasMagang"),
    ("ringkasan-8", "Ringkasan Bab 8"),
    ("latihan-8", "Latihan & Mini Project"),

    ("bab-9", "BAB 9 Menampilkan Daftar Banyak Data (ListView & GridView)"),
    ("sec-9-1", "9.1 Mengapa ListView.builder Lebih Aman daripada Column Panjang"),
    ("sec-9-2", "9.2 Menyusun Daftar Kontak Memakai ListView, Card, & ListTile"),
    ("sec-9-3", "9.3 Merangkai Etalase Banyak Kolom Memakai GridView.builder"),
    ("ringkasan-9", "Ringkasan Bab 9"),
    ("latihan-9", "Latihan & Mini Project"),

    ("bab-10", "BAB 10 Pewarnaan, Tema Aplikasi (ThemeData), & Material 3"),
    ("sec-10-1", "10.1 Mengenal Material Design 3 & ColorScheme.fromSeed"),
    ("sec-10-2", "10.2 Mengaktifkan Mode Terang & Mode Gelap Otomatis"),
    ("sec-10-3", "10.3 Mengambil Warna Tema Terpusat via Theme.of(context)"),
    ("ringkasan-10", "Ringkasan Bab 10"),
    ("latihan-10", "Latihan & Mini Project"),

    ("bab-11", "BAB 11 Berpindah Antarlayar Menggunakan Navigasi (Navigator)"),
    ("sec-11-1", "11.1 Konsep Tumpukan Layar: Navigator.push() & Navigator.pop()"),
    ("sec-11-2", "11.2 Mengirim Data ke Layar Kedua & Mengembalikan Nilai Balik"),
    ("sec-11-3", "11.3 Mengenal Named Routes & Pengantar go_router Modern"),
    ("ringkasan-11", "Ringkasan Bab 11"),
    ("latihan-11", "Latihan & Mini Project"),

    ("bab-12", "BAB 12 Aplikasi Interaktif: StatefulWidget & setState()"),
    ("sec-12-1", "12.1 Memahami State: Rumus Emas UI Berubah Saat Data Berubah"),
    ("sec-12-2", "12.2 Cara Kerja setState() & Siklus Hidup initState hingga dispose"),
    ("sec-12-3", "12.3 Aplikasi Praktik: Daftar Tugas Harian Interaktif (To-Do)"),
    ("ringkasan-12", "Ringkasan Bab 12"),
    ("latihan-12", "Latihan & Mini Project"),

    ("bab-13", "BAB 13 Formulir Masukan Pengguna (TextField, Form, & Validasi)"),
    ("sec-13-1", "13.1 Membaca Ketikan Pengguna via TextField & TextEditingController"),
    ("sec-13-2", "13.2 Mengamankan Isian Memakai TextFormField, Form, & Validasi"),
    ("sec-13-3", "13.3 Menggunakan Checkbox, Switch, & DropdownButton"),
    ("ringkasan-13", "Ringkasan Bab 13"),
    ("latihan-13", "Latihan & Mini Project"),

    ("bab-14", "BAB 14 Mengambil Data Internet (REST API) & Simpan Lokal"),
    ("sec-14-1", "14.1 Menambah Pustaka Tambahan dari pub.dev (http & shared_preferences)"),
    ("sec-14-2", "14.2 Mengambil Data JSON Internet Menggunakan async & FutureBuilder"),
    ("sec-14-3", "14.3 Menyimpan Pengaturan Lokal Permanen via SharedPreferences"),
    ("ringkasan-14", "Ringkasan Bab 14"),
    ("latihan-14", "Latihan & Mini Project"),

    ("bab-15", "BAB 15 Animasi Halus, Layar Responsif, & Detektif Error (Debugging)"),
    ("sec-15-1", "15.1 Animasi Otomatis Tanpa Rumus Rumit Memakai AnimatedContainer & Hero"),
    ("sec-15-2", "15.2 Desain Luwes di Layar HP & Tablet via MediaQuery & LayoutBuilder"),
    ("sec-15-3", "15.3 Memburu Bug UI dengan Widget Inspector & Tabel Error Pemula"),
    ("ringkasan-15", "Ringkasan Bab 15"),
    ("latihan-15", "Latihan & Mini Project"),

    ("bab-16", "BAB 16 Proyek Akhir: Aplikasi Catatan Belajar (CatatKu) & Rilis .apk"),
    ("sec-16-1", "16.1 Merancang Wireframe, Alur Layar, & Struktur Folder Proyek"),
    ("sec-16-2", "16.2 Membuat Model Data & Halaman Utama CatatKuApp"),
    ("sec-16-3", "16.3 Menambah Layar Form Catatan & Pengujian Lengkap"),
    ("sec-16-4", "16.4 Mengompilasi File Installer .apk untuk Ponsel Android Asli"),
    ("ringkasan-16", "Ringkasan Bab 16"),
    ("latihan-16", "Latihan & Mini Project"),

    ("penutup", "KATA PENUTUP PENULIS Langkah Selanjutnya"),
    ("lampiran-a", "LAMPIRAN Lampiran A: Referensi Cepat Widget Inti Flutter"),
    ("lampiran-b", "LAMPIRAN Lampiran B: Pemecahan Masalah & Error Umum Pemula"),
    ("lampiran-c", "LAMPIRAN Lampiran C: Cheat Sheet Terminal & Shortcut VS Code"),
    ("glosarium", "GLOSARIUM A–Z & INDEKS"),
]


def _page_has_marker(page_text: str, key: str, marker: str) -> bool:
    pt = page_text.replace("-", "")
    mk = marker.replace("-", "")
    if key.startswith("bab-"):
        prefix = f"BAB {key.split('-')[1]} "
        if mk.startswith(prefix):
            return prefix.strip() in pt and mk[len(prefix):] in pt
    if mk.startswith("KATA PENUTUP PENULIS "):
        return "KATA PENUTUP PENULIS" in pt and mk[len("KATA PENUTUP PENULIS "):] in pt
    if mk.startswith("LAMPIRAN Lampiran A:"):
        return "LAMPIRAN" in pt and "Lampiran A:" in pt
    if mk.startswith("LAMPIRAN "):
        return mk[len("LAMPIRAN "):] in pt
    return mk in pt


def compute_toc_pages(pages: list[str]) -> dict[str, str]:
    toc = {}
    toc_start = 0
    for idx, txt in enumerate(pages):
        if "DAFTAR ISI Contents" in txt:
            toc_start = idx
            break

    bab1_idx = toc_start + 1
    for idx in range(toc_start + 1, len(pages)):
        if "Pernahkah terlintas di benakmu bagaimana aplikasi kasir" in pages[idx]:
            bab1_idx = idx
            break

    for idx in range(0, bab1_idx):
        if "hak-cipta" not in toc and "KETENTUAN HAK CIPTA" in pages[idx] and "Sanksi Pelanggaran" in pages[idx]:
            toc["hak-cipta"] = str(idx + 1)
        if "kata-pengantar" not in toc and "KATA PENGANTAR" in pages[idx] and "DAFTAR ISI Contents" not in pages[idx]:
            toc["kata-pengantar"] = str(idx + 1)
        if "daftar-isi" not in toc and "DAFTAR ISI Contents" in pages[idx]:
            toc["daftar-isi"] = str(idx + 1)

    cur_idx = bab1_idx
    for key, marker in TOC_MARKERS:
        if key in ("hak-cipta", "kata-pengantar", "daftar-isi"):
            continue
        found = None
        for idx in range(cur_idx, len(pages)):
            if _page_has_marker(pages[idx], key, marker):
                found = idx
                break
        if found is None:
            raise RuntimeError(f"Marker not found after page {cur_idx + 1}: {key} -> {marker!r}")
        toc[key] = str(found + 1)
        cur_idx = found
    return toc


def main():
    scratch_pdf = os.path.join(
        "/home/dev-alvin/.gemini/antigravity/brain/c6b49394-5309-49b5-8fee-222878aa62e5/scratch",
        "flutter_pass1.pdf",
    )
    os.makedirs(os.path.dirname(scratch_pdf), exist_ok=True)
    result_dir = os.path.join(ROOT, "result")
    os.makedirs(result_dir, exist_ok=True)
    final_pdf = os.path.join(result_dir, "BUKU AJAR FLUTTER PERMATA.pdf")

    print("Pass 1: assembling HTML & printing PDF...")
    html_path = assemble_html(None)
    chrome_print_pdf(html_path, scratch_pdf)
    pages1 = extract_pages_text(scratch_pdf)
    print(f"Pass 1 rendered {len(pages1)} pages.")

    toc1 = compute_toc_pages(pages1)
    print("TOC computed. BAB 1 ->", toc1["bab-1"], "| Glosarium ->", toc1["glosarium"])

    print("Pass 2: injecting exact TOC page numbers & rendering final PDF...")
    html_path = assemble_html(toc1)
    chrome_print_pdf(html_path, final_pdf)
    pages2 = extract_pages_text(final_pdf)
    toc2 = compute_toc_pages(pages2)

    mismatches = [(k, toc1[k], toc2[k]) for k in toc1 if toc1[k] != toc2[k]]
    if mismatches:
        print("Page count shifted slightly in TOC; running Pass 3...", mismatches)
        html_path = assemble_html(toc2)
        chrome_print_pdf(html_path, final_pdf)
        pages3 = extract_pages_text(final_pdf)
        toc3 = compute_toc_pages(pages3)
        mismatches = [(k, toc2[k], toc3[k]) for k in toc2 if toc2[k] != toc3[k]]
        pages_final = pages3
    else:
        pages_final = pages2

    print(f"Final PDF generated: {final_pdf} ({len(pages_final)} pages, {os.path.getsize(final_pdf) // 1024} KB)")
    if mismatches:
        print("WARNING remaining TOC mismatches:", mismatches)
    else:
        print("100% TOC page numbers verified & synchronized!")


if __name__ == "__main__":
    main()
