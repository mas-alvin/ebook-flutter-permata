#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compiler Buku Panduan Flutter Front-End Format A5 (Edisi Alfiansyah)
Sesuai format dan layout template.pdf:
- Tanpa Bab 0 (Langsung mulai dari BAB 1)
- Daftar Isi Interaktif (Bisa diklik langsung menuju Bab dan Subbab tujuan)
- Penomoran Sejajar Tanpa Tabulasi Baris Pertama (text-indent: 0 !important)
- Konfigurasi Ekstensi & Tampilan VS Code Mobile Lengkap (Garis UI Guides, Bracket Pair, settings.json, Terminal)
- Menggunakan Cover Depan dan Kotak Bab yang disediakan pengguna
- Menggunakan Gambar Ilustrasi AI Berkualitas Tinggi dengan Caption GAMBAR : ...
"""

import os
import subprocess
import re

WORKSPACE = "/home/dev-alvin/PROJECTS/MOBILE/buku flutter"
HTML_OUTPUT = os.path.join(WORKSPACE, "Buku_Panduan_Flutter_Frontend.html")
PDF_OUTPUT = os.path.join(WORKSPACE, "Buku_Panduan_Flutter_Frontend.pdf")
MD_OUTPUT = os.path.join(WORKSPACE, "BUKU_PANDUAN_FLUTTER_FRONTEND.md")

def generate_book_html():
    return """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>FLUTTER FUNDAMENTAL UNTUK PEMULA - ALFIANSYAH</title>
<style>
  /* ==============================================================
     PENGATURAN TATA LETAK CETAK STANDAR A5 (PERSIS TEMPLATE.PDF)
     Ukuran fisik halaman: 148mm x 210mm (419.55pt x 595.3pt)
     Batas Margin: Kiri 36pt, Kanan 36pt, Atas 36pt, Bawah 34pt
     ============================================================== */
  @page {
    size: 148mm 210mm;
    margin: 36pt 36pt 48pt 36pt; /* Margin bawah 48pt agar footer tidak mepet */
  }
  
  /* Halaman Pertama (Cover Penuh Tanpa Margin & Footer) */
  @page:first {
    margin: 0;
    @bottom-left { content: none; }
    @bottom-right { content: none; }
  }

  /* Halaman Kiri (Genap) - Tanpa garis pembatas, jarak dari bawah 30pt aman */
  @page:left {
    @bottom-left {
      content: "FLUTTER FUNDAMENTAL UNTUK PEMULA";
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
    @bottom-right {
      content: counter(page);
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
  }

  /* Halaman Kanan (Ganjil) - Tanpa garis pembatas, jarak dari bawah 30pt aman */
  @page:right {
    @bottom-left {
      content: counter(page);
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
    @bottom-right {
      content: "FLUTTER FUNDAMENTAL UNTUK PEMULA";
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
  }

  /* Tipografi Global */
  body {
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    font-size: 9.8pt;
    line-height: 1.28; /* Jarak baris rapat dan elegan persis template.pdf */
    color: #000000;
    margin: 0;
    padding: 0;
    background: #FFFFFF;
  }

  /* Paragraf Standar Buku: Rata Kanan-Kiri & Indentasi Baris Pertama 20pt (~1.8em) */
  p {
    text-align: justify;
    text-justify: inter-word;
    text-indent: 20pt;
    margin: 0 0 5pt 0;
  }

  p.no-indent {
    text-indent: 0 !important;
  }

  /* ==============================================================
     ATURAN PENOMORAN SEJAJAR (DILARANG TABULASI PADA NOMOR)
     ============================================================== */
  ol, ul {
    margin: 4pt 0 7pt 0;
    padding-left: 18pt;
    list-style-position: outside;
  }
  ol li, ul li {
    text-indent: 0 !important; /* DILARANG TABULASI BARIS PERTAMA */
    text-align: justify;
    margin-bottom: 4pt;
    line-height: 1.28;
    padding-left: 2pt;
  }
  p.num-item {
    text-indent: 0 !important; /* DILARANG TABULASI BARIS PERTAMA */
    display: flex;
    align-items: flex-start;
    margin: 0 0 4pt 0;
    text-align: justify;
    line-height: 1.28;
  }
  p.num-item .n-badge {
    display: inline-block;
    width: 18pt;
    flex-shrink: 0;
    font-weight: bold;
    text-align: left;
  }

  /* Pemutus Halaman */
  .page-break {
    page-break-after: always;
    break-after: page;
  }

  /* Cover Penuh (Halaman 1) */
  .cover-page {
    width: 148mm;
    height: 210mm;
    page-break-after: always;
    break-after: page;
    margin: 0;
    padding: 0;
  }
  .cover-image {
    width: 148mm;
    height: 210mm;
    object-fit: fill;
    display: block;
  }

  /* Halaman Judul & Metadata (Halaman 2) */
  .title-page {
    page-break-after: always;
    break-after: page;
    text-align: center !important;
    padding-top: 35pt;
    height: 440pt;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    box-sizing: border-box;
  }
  .title-page div {
    width: 100%;
    text-align: center !important;
  }
  .title-page h1 {
    font-size: 15pt;
    font-weight: bold;
    margin: 0 0 6pt 0;
    letter-spacing: 0.5px;
    text-align: center !important;
    text-indent: 0 !important;
    width: 100%;
  }
  .title-page .subtitle {
    font-size: 10pt;
    font-style: italic;
    margin: 0;
    color: #333333;
    text-indent: 0 !important;
    text-align: center !important;
    width: 100%;
  }
  .title-page .edition {
    font-size: 9.5pt;
    font-weight: bold;
    margin: 0;
    text-indent: 0 !important;
    text-align: center !important;
    line-height: 1.5;
    width: 100%;
  }
  .title-page .credits {
    text-align: center !important;
    font-size: 9pt;
    line-height: 1.8;
    margin: 0;
    width: 100%;
  }
  .title-page .credits p,
  .title-page p {
    text-indent: 0 !important;
    text-align: center !important;
    margin: 0 0 2pt 0;
    width: 100%;
  }

  /* Halaman Hak Cipta (Halaman 3) */
  .copyright-page {
    page-break-after: always;
    break-after: page;
    padding-top: 10mm;
    font-size: 8.8pt;
    line-height: 1.45;
  }
  .copyright-page h2 {
    text-align: center;
    font-size: 10.5pt;
    font-weight: bold;
    margin-bottom: 14pt;
  }
  .copyright-page p {
    text-indent: 0;
    margin-bottom: 6pt;
  }
  .copyright-page ol {
    margin: 0 0 8pt 14pt;
    padding: 0;
  }
  .copyright-page li {
    text-align: justify;
    margin-bottom: 6pt;
    text-indent: 0 !important;
  }

  /* Halaman Kata Pengantar (Halaman 4) */
  .preface-page {
    page-break-after: always;
    break-after: page;
    padding-top: 0;
    font-size: 9.5pt;
  }
  .preface-page h2 {
    text-align: center;
    font-size: 11pt;
    font-weight: bold;
    margin-bottom: 10pt;
  }
  .preface-page p {
    margin-bottom: 5pt;
    line-height: 1.35;
  }

  /* ==============================================================
     HALAMAN DAFTAR ISI INTERAKTIF (BISA DIKLIK)
     ============================================================== */
  .toc-page {
    page-break-after: always;
    break-after: page;
    padding-top: 0;
  }
  .toc-page h2 {
    text-align: center;
    font-size: 11.5pt;
    font-weight: bold;
    margin-bottom: 4pt;
  }
  .toc-subtitle {
    text-align: center;
    font-style: italic;
    font-size: 9.5pt;
    margin-bottom: 14pt;
    text-indent: 0;
  }
  .toc-list {
    font-size: 9pt;
    line-height: 1.55;
  }
  .toc-link {
    text-decoration: none;
    color: #000000;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 2pt;
  }
  .toc-link:hover {
    color: #02569B;
  }
  .toc-chapter {
    font-weight: bold;
    margin-top: 6pt;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    text-decoration: none;
    color: #000000;
    page-break-after: avoid;
    break-after: avoid;
  }
  .toc-chapter:hover {
    color: #02569B;
  }
  .toc-sub {
    padding-left: 14pt;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    text-decoration: none;
    color: #000000;
  }
  .toc-sub:hover {
    color: #02569B;
  }
  .toc-dots {
    flex: 1;
    border-bottom: 1px dotted #666666;
    margin: 0 4pt 3pt 4pt;
  }

  /* ==============================================================
     HEADER BAB (PERSIS TEMPLATE.PDF)
     DILARANG MARGIN TOP BERLEBIHAN!
     Kotak dan judul bab mulai tepat pada batas margin atas (36pt)
     ============================================================== */
  .chapter-header {
    page-break-before: always;
    break-before: page;
    display: flex;
    align-items: center;
    margin-top: 0 !important;
    padding-top: 0 !important;
    margin-bottom: 20pt;
  }
  .chapter-badge-container {
    position: relative;
    width: 68pt;
    height: 54pt;
    flex-shrink: 0;
    margin-right: 14pt;
  }
  .chapter-badge-img {
    width: 68pt;
    height: 54pt;
    display: block;
  }
  .chapter-badge-text {
    position: absolute;
    top: 48%;
    left: 54%;
    transform: translate(-50%, -50%);
    font-size: 13pt;
    font-weight: bold;
    color: #000000;
    white-space: nowrap;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    letter-spacing: 0.5px;
  }
  .chapter-title-text {
    font-size: 14.5pt;
    font-weight: bold;
    line-height: 1.22;
    color: #000000;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
  }

  /* Subbab */
  h3.subbab {
    font-size: 10.8pt;
    font-weight: bold;
    margin: 10pt 0 3pt 0;
    text-indent: 0;
    page-break-after: avoid;
    break-after: avoid;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
  }

  /* ==============================================================
     ILUSTRASI GAMBAR & CAPTION (PERSIS TEMPLATE.PDF)
     Ukuran proporsional, tanpa bayangan tebal atau border abu-abu
     ============================================================== */
  .book-figure {
    margin: 10pt auto 10pt auto;
    text-align: center;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .book-figure img {
    max-width: 290pt; /* Proporsional persis template.pdf */
    max-height: 145pt;
    height: auto;
    border-radius: 3px;
    display: block;
    margin: 0 auto;
    box-shadow: none !important;
    border: none !important;
  }
  .book-caption {
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    font-size: 8.8pt;
    font-style: italic;
    color: #000000;
    text-align: center;
    margin-top: 4pt;
    margin-bottom: 8pt;
    line-height: 1.25;
    padding: 0 10pt;
    text-indent: 0;
  }

  /* ==============================================================
     BLOK KODE PROGRAM (PERSIS TEMPLATE.PDF)
     Bersih tanpa background abu-abu gelap dan border tebal
     ============================================================== */
  pre.code-block {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 4pt 0 4pt 18pt;
    font-family: "Ubuntu", "Liberation Mono", Consolas, monospace;
    font-size: 8.6pt;
    line-height: 1.25;
    color: #000000;
    overflow-x: auto;
    margin: 3pt 0 4pt 0;
    white-space: pre-wrap;
    page-break-inside: auto !important;
    break-inside: auto !important;
  }
  code {
    font-family: "Ubuntu", "Liberation Mono", Consolas, monospace;
    font-size: 8.8pt;
    background: transparent;
    padding: 0;
  }

  /* Ringkasan & Latihan Mandiri */
  .section-summary-title {
    font-size: 10.5pt;
    font-weight: bold;
    margin-top: 8pt;
    margin-bottom: 2pt;
    text-indent: 0;
    page-break-after: avoid;
  }
  .exercise-list {
    margin: 2pt 0 6pt 14pt;
    padding: 0;
    font-size: 9.5pt;
    line-height: 1.35;
  }
  .exercise-list li {
    margin-bottom: 2pt;
    text-align: justify;
    text-indent: 0 !important;
  }

  /* Kotak Catatan / Highlight */
  .info-box {
    border-left: 2.5pt solid #1E293B;
    background: #F8FAFC;
    padding: 6pt 10pt;
    margin: 8pt 0;
    font-size: 9pt;
    line-height: 1.3;
  }
  .info-box p {
    text-indent: 0;
    margin-bottom: 3pt;
  }
  .info-box p:last-child {
    margin-bottom: 0;
  }
</style>
</head>
<body>

  <!-- ==============================================================
       HALAMAN 1: COVER DEPAN RESMI (DARI USER)
       ============================================================== -->
  <div class="cover-page">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/book_cover.jpg" class="cover-image" alt="Sampul Buku Flutter Fundamental Untuk Pemula">
  </div>

  <!-- ==============================================================
       HALAMAN 2: HALAMAN JUDUL & INFORMASI PENERBITAN
       ============================================================== -->
  <div class="title-page">
    <div>
      <h1>FLUTTER FUNDAMENTAL UNTUK PEMULA</h1>
      <p class="subtitle">Menguasai Seni Menata Layout & Frontend Mobile dari Nol.</p>
    </div>

    <div>
      <p class="edition">
        EDISI TERBARU 2026<br>
        Disusun oleh: Alfiansyah
      </p>
    </div>

    <div class="credits">
      <p><strong>Penulis:</strong> Alfiansyah</p>
      <p><strong>Penyunting:</strong> Tim Review Mobile Engineering</p>
      <p><strong>Desainer Sampul:</strong> Tim Desain PERMATA</p>
      <p><strong>Penata Letak:</strong> Mobile Front-End Editorial Guild</p>
    </div>
  </div>

  <!-- ==============================================================
       HALAMAN 3: KETENTUAN HAK CIPTA
       ============================================================== -->
  <div class="copyright-page">
    <h2>KETENTUAN HAK CIPTA</h2>
    <p>
      Sanksi Pelanggaran Undang-Undang Republik Indonesia Undang-Undang Nomor 28 Tahun 2014 tentang Hak Cipta Pasal 113:
    </p>
    <ol>
      <li>Setiap Orang yang dengan tanpa hak melakukan pelanggaran hak ekonomi sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf i untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 1 (satu) tahun dan/atau pidana denda paling banyak Rp 100.000.000,00 (seratus juta rupiah).</li>
      <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf c, huruf d, huruf f, dan/atau huruf h untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 3 (tiga) tahun dan/atau pidana denda paling banyak Rp 500.000.000,00 (lima ratus juta rupiah).</li>
      <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf a, huruf b, huruf e, dan/atau huruf g untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 4 (empat) tahun dan/atau pidana denda paling banyak Rp 1.000.000.000,00 (satu miliar rupiah).</li>
    </ol>
  </div>

  <!-- ==============================================================
       HALAMAN 4: KATA PENGANTAR
       ============================================================== -->
  <div class="preface-page">
    <h2>KATA PENGANTAR</h2>
    <p>
      Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa. Berkat rahmat-Nya, buku <em>Flutter Fundamental untuk Pemula: Menguasai Seni Menata Layout & Frontend Mobile dari Nol</em> ini dapat hadir di hadapan pembaca dan rekan-rekan mahasiswa.
    </p>
    <p>
      Banyak orang yang baru mulai belajar mobile merasa bahwa Flutter itu rumit karena tumpukan kurung siku bertingkat. Padahal, Flutter adalah teknologi antarmuka paling menyenangkan di dunia saat ini. Beberapa baris kode terstruktur rapi sudah mampu melukis tampilan yang indah, hidup, dan responsif di layar Android maupun iOS secara bersamaan. Buku ini ditulis agar keseruan merakit tata letak mobile dapat dirasakan sejak halaman pertama.
    </p>
    <p>
      Buku ini ditujukan bagi mahasiswa teknik informatika, peserta magang front-end mobile, maupun siapa saja yang ingin melangkah di dunia rekayasa aplikasi bergerak. Penjelasannya mengedepankan analogi visual dunia nyata: balok Lego, denah rumah, etalase toko, kanvas pelukis, dan lemari pakaian, dipadukan infografis edukatif berkualitas agar konsep dipahami sebelum menuliskan kode.
    </p>
    <p>
      Setiap bab disusun sistematis: tujuan belajar, analogi visual, konsep inti, studi kasus kode praktis yang dapat langsung dijalankan, hingga latihan mandiri. Penulis menyarankan pembaca untuk tidak hanya membaca, tetapi juga mengetik dan menjalankan setiap contoh kode di komputer masing-masing.
    </p>
    <p>
      Penulis berterima kasih kepada keluarga besar PERMATA (Persatuan Mahasiswa Teknik Informatika) serta seluruh pihak yang telah mendukung terbitnya buku ini. Kritik dan saran pembaca sangat diharapkan demi penyempurnaan buku ini di edisi berikutnya.
    </p>
    <p class="no-indent" style="text-align: right; margin-right: 15pt; margin-top: 8pt;">
      Pamekasan, 2026<br><br>
      <strong>Alfiansyah & Tim Penulis</strong>
    </p>
  </div>

  <!-- ==============================================================
       HALAMAN 5-8: DAFTAR ISI INTERAKTIF (BISA DIKLIK MENUJU HALAMAN)
       ============================================================== -->
  <div class="toc-page">
    <h2>DAFTAR ISI</h2>
    <p class="toc-subtitle">Contents</p>

    <div class="toc-list">
      <a href="#hakcipta" class="toc-link"><span>KETENTUAN HAK CIPTA</span><span class="toc-dots"></span><span>3</span></a>
      <a href="#katapengantar" class="toc-link"><span>KATA PENGANTAR</span><span class="toc-dots"></span><span>4</span></a>
      <a href="#daftarisi" class="toc-link"><span>DAFTAR ISI</span><span class="toc-dots"></span><span>5</span></a>

      <a href="#bab1" class="toc-chapter"><span>BAB 1 Mengenal Flutter, Lingkungan Kerja, dan Program Pertama</span><span class="toc-dots"></span><span>9</span></a>
      <a href="#sub1_1" class="toc-sub"><span>1.1 Mengapa Belajar Mobile dan Mengapa Flutter?</span><span class="toc-dots"></span><span>9</span></a>
      <a href="#sub1_2" class="toc-sub"><span>1.2 Cara Kerja Flutter: Impeller, Skia, dan Mental Model Widget Tree</span><span class="toc-dots"></span><span>11</span></a>
      <a href="#sub1_3" class="toc-sub"><span>1.3 Spesifikasi Komputer yang Direkomendasikan</span><span class="toc-dots"></span><span>13</span></a>
      <a href="#sub1_4" class="toc-sub"><span>1.4 Panduan Instalasi di Linux (Ubuntu, Debian, Fedora, Arch)</span><span class="toc-dots"></span><span>14</span></a>
      <a href="#sub1_5" class="toc-sub"><span>1.5 Panduan Instalasi di Microsoft Windows (10/11)</span><span class="toc-dots"></span><span>16</span></a>
      <a href="#sub1_6" class="toc-sub"><span>1.6 Konfigurasi Visual Studio Code: Ekstensi, Garis Panduan, dan Settings</span><span class="toc-dots"></span><span>18</span></a>
      <a href="#sub1_7" class="toc-sub"><span>1.7 Menyiapkan Mesin Pengujian: Emulator Android vs HP Fisik</span><span class="toc-dots"></span><span>21</span></a>
      <a href="#sub1_8" class="toc-sub"><span>1.8 Diagnosis Sistem dengan flutter doctor</span><span class="toc-dots"></span><span>22</span></a>
      <a href="#sub1_9" class="toc-sub"><span>1.9 Menjalankan Program Pertama: flutter create & Hot Reload</span><span class="toc-dots"></span><span>23</span></a>
      <a href="#sub1_10" class="toc-sub"><span>1.10 Misi Magang 1: Merakit Kartu Identitas Digital Magang</span><span class="toc-dots"></span><span>25</span></a>


      <a href="#bab2" class="toc-chapter"><span>BAB 2 Kerangka Rumah Aplikasi: Scaffold dan SafeArea</span><span class="toc-dots"></span><span>29</span></a>
      <a href="#sub2_1" class="toc-sub"><span>2.1 Menjinakkan Poni Layar dengan SafeArea</span><span class="toc-dots"></span><span>29</span></a>
      <a href="#sub2_2" class="toc-sub"><span>2.2 Rangka Gedung Bertingkat: Anatomi Scaffold</span><span class="toc-dots"></span><span>31</span></a>
      <a href="#sub2_3" class="toc-sub"><span>2.3 Slot Arsitektur: AppBar, Body, FAB, dan BottomNavigationBar</span><span class="toc-dots"></span><span>33</span></a>
      <a href="#sub2_4" class="toc-sub"><span>2.4 Misi Magang 2: Merancang Halaman Depan Artisan Coffee House</span><span class="toc-dots"></span><span>36</span></a>

      <a href="#bab3" class="toc-chapter"><span>BAB 3 Fondasi Layout 1 Dimensi: Keajaiban Row dan Column</span><span class="toc-dots"></span><span>41</span></a>
      <a href="#sub3_1" class="toc-sub"><span>3.1 Navigasi Dua Sumbu: MainAxis vs CrossAxis</span><span class="toc-dots"></span><span>41</span></a>
      <a href="#sub3_2" class="toc-sub"><span>3.2 Menjinakkan Garis Belang Kuning-Hitam (RenderFlex Overflow)</span><span class="toc-dots"></span><span>44</span></a>
      <a href="#sub3_3" class="toc-sub"><span>3.3 Pasukan Penyelamat: Expanded, Flexible, dan Spacer</span><span class="toc-dots"></span><span>46</span></a>
      <a href="#sub3_4" class="toc-sub"><span>3.4 Misi Magang 3: Membangun Kartu Statistik Profil Pengguna</span><span class="toc-dots"></span><span>49</span></a>

      <a href="#bab4" class="toc-chapter"><span>BAB 4 Kotak Ajaib & Dunia Berlapis: Container dan Stack</span><span class="toc-dots"></span><span>53</span></a>
      <a href="#sub4_1" class="toc-sub"><span>4.1 Wadah Serbaguna: Box Model Container</span><span class="toc-dots"></span><span>53</span></a>
      <a href="#sub4_2" class="toc-sub"><span>4.2 Seni Mendekorasi Kartu dengan BoxDecoration</span><span class="toc-dots"></span><span>55</span></a>
      <a href="#sub4_3" class="toc-sub"><span>4.3 Menata Lapisan Tiga Dimensi: Stack dan Positioned</span><span class="toc-dots"></span><span>57</span></a>
      <a href="#sub4_4" class="toc-sub"><span>4.4 Misi Magang 4: Merancang Kartu Kredit Digital Neumorphic</span><span class="toc-dots"></span><span>60</span></a>


      <a href="#bab5" class="toc-chapter"><span>BAB 5 Menjinakkan Konten Panjang: ListView dan GridView</span><span class="toc-dots"></span><span>65</span></a>
      <a href="#sub5_1" class="toc-sub"><span>5.1 Mengapa Column Biasa Menyerah pada Konten Panjang?</span><span class="toc-dots"></span><span>65</span></a>
      <a href="#sub5_2" class="toc-sub"><span>5.2 Rahasia Virtualisasi: ListView.builder untuk Ribuan Data</span><span class="toc-dots"></span><span>67</span></a>
      <a href="#sub5_3" class="toc-sub"><span>5.3 Menata Etalase Produk E-Commerce dengan GridView</span><span class="toc-dots"></span><span>70</span></a>
      <a href="#sub5_4" class="toc-sub"><span>5.4 Misi Magang 5: Merakit Halaman Menu Restoran & Katalog</span><span class="toc-dots"></span><span>73</span></a>

      <a href="#bab6" class="toc-chapter"><span>BAB 6 Jiwa dari Desain: Tipografi, Warna, dan Gambar</span><span class="toc-dots"></span><span>79</span></a>
      <a href="#sub6_1" class="toc-sub"><span>6.1 Hirarki Tipografi: Mengarahkan Pandangan Pengguna</span><span class="toc-dots"></span><span>79</span></a>
      <a href="#sub6_2" class="toc-sub"><span>6.2 Palet Warna Harmonis Material Design 3</span><span class="toc-dots"></span><span>81</span></a>
      <a href="#sub6_3" class="toc-sub"><span>6.3 Menangani Gambar Nyata: Loading State & Error Handling</span><span class="toc-dots"></span><span>83</span></a>
      <a href="#sub6_4" class="toc-sub"><span>6.4 Misi Magang 6: Merancang Banner Majalah Tren Teknologi</span><span class="toc-dots"></span><span>86</span></a>

      <a href="#bab7" class="toc-chapter"><span>BAB 7 Menghidupkan Layar: StatefulWidget dan Gestur</span><span class="toc-dots"></span><span>91</span></a>
      <a href="#sub7_1" class="toc-sub"><span>7.1 Memahami State: Patung Lilin vs Robot Bernapas</span><span class="toc-dots"></span><span>91</span></a>
      <a href="#sub7_2" class="toc-sub"><span>7.2 Ritual Sakral setState() dan Re-render Layar</span><span class="toc-dots"></span><span>93</span></a>
      <a href="#sub7_3" class="toc-sub"><span>7.3 Merasakan Sentuhan: InkWell vs GestureDetector</span><span class="toc-dots"></span><span>95</span></a>
      <a href="#sub7_4" class="toc-sub"><span>7.4 Misi Magang 7: Tombol Like Reaktif & Counter Belanja</span><span class="toc-dots"></span><span>98</span></a>


      <a href="#bab8" class="toc-chapter"><span>BAB 8 Pintu Gerbang Informasi: Formulir & Validasi Elegan</span><span class="toc-dots"></span><span>103</span></a>
      <a href="#sub8_1" class="toc-sub"><span>8.1 Juru Tulis Kotak Teks: TextEditingController & FocusNode</span><span class="toc-dots"></span><span>103</span></a>
      <a href="#sub8_2" class="toc-sub"><span>8.2 Dekorasi Input yang Memanjakan Mata (InputDecoration)</span><span class="toc-dots"></span><span>105</span></a>
      <a href="#sub8_3" class="toc-sub"><span>8.3 Misi Magang 8: Halaman Masuk Akun dengan Toggle Password</span><span class="toc-dots"></span><span>108</span></a>

      <a href="#bab9" class="toc-chapter"><span>BAB 9 Satu Kode Semua Layar: Layout Responsif & Adaptif</span><span class="toc-dots"></span><span>113</span></a>
      <a href="#sub9_1" class="toc-sub"><span>9.1 Filosofi Air Bruce Lee: Mengalir Menemui Wadah</span><span class="toc-dots"></span><span>113</span></a>
      <a href="#sub9_2" class="toc-sub"><span>9.2 Mengukur Layar dengan MediaQuery vs LayoutBuilder</span><span class="toc-dots"></span><span>115</span></a>
      <a href="#sub9_3" class="toc-sub"><span>9.3 Mengatasi Baris Berdesakan dengan Widget Wrap</span><span class="toc-dots"></span><span>117</span></a>
      <a href="#sub9_4" class="toc-sub"><span>9.4 Misi Magang 9: Dashboard Analitik Multi-Perangkat (HP & Tablet)</span><span class="toc-dots"></span><span>119</span></a>

      <a href="#bab10" class="toc-chapter"><span>BAB 10 Karya Akhir: Animasi Mikro & Proyek Capstone</span><span class="toc-dots"></span><span>125</span></a>
      <a href="#sub10_1" class="toc-sub"><span>10.1 Bumbu Rahasia Chef: Animasi Halus Tanpa Pusing</span><span class="toc-dots"></span><span>125</span></a>
      <a href="#sub10_2" class="toc-sub"><span>10.2 Keajaiban Gambar Terbang Melintasi Layar: Hero Widget</span><span class="toc-dots"></span><span>127</span></a>
      <a href="#sub10_3" class="toc-sub"><span>10.3 Capstone Project: Membangun Aplikasi BiteGo Gourmet Delivery</span><span class="toc-dots"></span><span>129</span></a>
      <a href="#sub10_4" class="toc-sub"><span>10.4 Panduan Evaluasi & Kelulusan Magang Front-End</span><span class="toc-dots"></span><span>136</span></a>
    </div>
  </div>

  <!-- ==============================================================
       BAB 1: MENGENAL FLUTTER, LINGKUNGAN KERJA, & PROGRAM PERTAMA
       ============================================================== -->
  <div id="bab1" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 1</div>
    </div>
    <div class="chapter-title-text">Mengenal Flutter, Lingkungan Kerja, dan Program Pertama</div>
  </div>

  <p>
    Selamat datang di pos pemberangkatan pertama. Sebelum seorang insinyur membangun gedung pencakar langit megah, ia wajib menguji kekokohan pondasi dan memastikan kotak perkakasnya terpasang sempurna. Di dunia pengembangan antarmuka mobile, laptop dan sistem operasi Anda adalah mesin tempur utama. Di bab ini, kita akan mempelajari filosofi Flutter, menyiapkan lingkungan kerja dari instalasi SDK, konfigurasi Visual Studio Code bergaris panduan profesional, hingga program perdana Anda menyala di layar ponsel.
  </p>
  <p>
    Kita tidak akan membiarkan Anda tersesat dalam baris-baris perintah terminal yang membingungkan. Setiap tahapan dirancang sistematis, baik untuk pengguna Linux maupun Microsoft Windows, lengkap dengan penanganan masalah yang sering membuat pemula menyerah di hari pertama.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab1_mental_model.jpg" alt="Mental Model Flutter Lego dan Impeller">
    <div class="book-caption">GAMBAR : Mental model Flutter: Konsep balok Lego Widget Tree dan pelukis digital Impeller yang melukis 120 FPS langsung di atas kanvas.</div>
  </div>

  <h3 id="sub1_1" class="subbab">1.1 Mengapa Belajar Mobile dan Mengapa Flutter?</h3>
  <p>
    Mungkin Anda bertanya, mengapa kita memilih Flutter untuk membangun antarmuka mobile? Jawabannya sederhana: efisiensi dan kendali mutlak atas piksel. Di era sebelum Flutter, sebuah perusahaan terpaksa mempekerjakan dua tim terpisah: satu tim menulis kode Java/Kotlin untuk Android, dan tim lain menulis Swift/Objective-C untuk iOS. Hasilnya sering kali berbeda gaya dan membutuhkan biaya ganda.
  </p>
  <p>
    Flutter memecahkan masalah tersebut dengan pendekatan revolusioner: <em>satu basis kode untuk semua platform</em>. Namun tidak seperti teknologi lawas yang membungkus halaman web lambat di dalam aplikasi (Webview), Flutter bertindak sebagai mesin grafis mandiri yang mengompilasi kode ke instruksi mesin asli.
  </p>

  <h3 id="sub1_2" class="subbab">1.2 Cara Kerja Flutter: Impeller, Skia, dan Mental Model Widget Tree</h3>
  <p>
    Tahukah Anda mengapa animasi Flutter terasa begitu mulus di angka 60 hingga 120 frame per detik? Sistem operasi Android maupun iOS hanya meminjamkan satu helai kain kanvas kosong seukuran layar handphone kepada Flutter.
  </p>
  <p>
    Flutter membawa pelukis mahirnya sendiri bernama <strong>Impeller</strong> (dan Skia pada arsitektur sebelumnya). Flutter tidak meminta bantuan tombol bawaan Android yang kaku atau tombol iOS yang berbeda ukuran. Pelukis Impeller mengambil kuas digitalnya, lalu melukis setiap bayangan tombol, lengkungan sudut, dan gradien warna langsung di atas kanvas perangkat keras GPU.
  </p>
  <div class="info-box">
    <p><strong>"Everything is a Widget" (Segala Sesuatu adalah Widget).</strong></p>
    <p>Sebuah tombol adalah widget. Teks adalah widget. Warna latar belakang adalah widget. Pengatur jarak (padding) adalah widget. Bahkan aturan posisi agar suatu elemen berada tepat di tengah layar (Center) juga adalah sebuah widget!</p>
  </div>

  <h3 id="sub1_3" class="subbab">1.3 Spesifikasi Komputer yang Direkomendasikan</h3>
  <p class="no-indent">
    Sebelum mengunduh berkas installer yang berukuran ratusan megabita, mari kita pastikan mesin komputermu siap menghadapi proses kompilasi kode mobile:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Sistem Operasi:</strong> Linux 64-bit (Ubuntu 20.04/22.04 LTS, Debian, Fedora, Arch) atau Microsoft Windows 10/11 64-bit.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Memori RAM:</strong> Minimal 8 GB. Namun, jika Anda berencana menjalankan emulator Android virtual di laptop yang sama, 16 GB adalah standar kenyamanan industri.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Penyimpanan Disk:</strong> Sediakan minimal 15 GB ruang kosong. Disarankan menggunakan SSD (Solid State Drive) agar proses build gradle tidak memakan waktu berlama-lama.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Koneksi Internet:</strong> Stabil untuk proses download pertama komponen Android SDK dan pustaka dependencies.</span></p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab0_setup_flow.jpg" alt="Alur Instalasi Flutter Linux dan Windows">
    <div class="book-caption">GAMBAR : Diagram alur proses instalasi dan konfigurasi lingkungan kerja Flutter SDK pada Linux dan Windows hingga siap diuji coba di ponsel.</div>
  </div>

  <h3 id="sub1_4" class="subbab">1.4 Panduan Instalasi di Linux (Ubuntu, Debian, Fedora, Arch)</h3>
  <p>
    Bagi rekan-rekan pengguna Linux, buka terminal kesayanganmu (<code>Ctrl + Alt + T</code>), lalu pasang perkakas dasar build tools yang dibutuhkan Flutter engine:
  </p>
  <pre class="code-block">sudo apt update
sudo apt install -y curl git unzip xz-utils zip libglu1-mesa \
  clang cmake ninja-build pkg-config libgtk-3-dev</pre>
  <p>
    Selanjutnya, buat folder development di direktori Home dan unduh Flutter SDK resmi dari cabang stabil (stable channel):
  </p>
  <pre class="code-block">mkdir -p ~/development
cd ~/development
git clone https://github.com/flutter/flutter.git -b stable</pre>
  <p>
    Sekarang, daftarkan folder biner Flutter ke variabel lingkungan sistem (PATH) secara permanen. Buka berkas konfigurasi shell dengan editor teks:
  </p>
  <pre class="code-block">nano ~/.bashrc
# Tambahkan di baris paling bawah:
export PATH="$PATH:$HOME/development/flutter/bin"</pre>
  <p>
    Simpan dengan menekan <code>Ctrl + O</code>, tekan <code>Enter</code>, lalu keluar dengan <code>Ctrl + X</code>. Terapkan perubahan tersebut tanpa restart:
  </p>
  <pre class="code-block">source ~/.bashrc</pre>

  <h3 id="sub1_5" class="subbab">1.5 Panduan Instalasi di Microsoft Windows (10/11)</h3>
  <p class="no-indent">
    Bagi rekan-rekan pengguna Windows, ikuti panduan berikut dengan teliti agar terhindar dari kendala izin akses sistem:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Unduh berkas resmi <code>flutter_windows_stable.zip</code> dari portal resmi <em>docs.flutter.dev</em>.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Buat folder baru di drive <code>C:</code> dengan nama <code>src</code> (menjadi <code>C:\\src</code>).</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Ekstrak arsip zip ke dalam folder tersebut hingga strukturnya menjadi <code>C:\\src\\flutter</code>.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Peringatan Penting:</strong> Jangan pernah mengekstrak Flutter ke dalam folder <code>C:\\Program Files\\</code> karena sistem proteksi hak administrator Windows akan mengunci skrip otomatis Flutter.</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span>Daftarkan PATH: Buka pencarian Windows, ketik <em>"env"</em>, pilih <em>Edit the system environment variables</em>, klik tombol <em>Environment Variables</em>, cari baris <em>Path</em> di bagian User variables, klik <em>New</em>, lalu masukkan: <code>C:\\src\\flutter\\bin</code>.</span></p>

  <h3 id="sub1_6" class="subbab">1.6 Konfigurasi Visual Studio Code: Ekstensi, Garis Panduan, dan Settings</h3>
  <p>
    Visual Studio Code adalah editor paling populer dan ringan untuk merakit aplikasi Flutter. Namun, untuk mendapatkan kenyamanan ngoding mobile kelas industri, kita harus mengaktifkan ekstensi, garis panduan pohon widget horisontal-vertikal, serta penataan terminal terintegrasi yang rapi.
  </p>
  <p class="no-indent">
    <strong>A. Ekstensi Wajib yang Harus Dipasang:</strong>
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Flutter (oleh Dart Code):</strong> Ekstensi resmi Google untuk kompilasi, debugging, widget inspector, dan Hot Reload.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Dart (oleh Dart Code):</strong> Bahasa server analisis sintaks, autocomplete cerdas, dan refactoring otomatis.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Pubspec Assist:</strong> Memudahkan pencarian dan pemasangan paket dependency di <code>pubspec.yaml</code> secara otomatis tanpa membuka browser.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Error Lens:</strong> Menampilkan pesan kesalahan kode langsung inline di samping baris editor tanpa perlu membuka panel bawah.</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span><strong>Material Icon Theme:</strong> Menampilkan ikon folder dan file Flutter yang khas, berwarna, dan mudah dibedakan saat navigasi proyek.</span></p>

  <p class="no-indent" style="margin-top: 10pt;">
    <strong>B. Mengaktifkan Garis Panduan Pohon Widget (UI Guides, Indentation, & Rulers):</strong>
  </p>
  <p>
    Di dunia koding mobile Flutter, seluruh antarmuka tersusun dalam sarang kurung siku bertingkat. Jika tidak ada garis pemandu, mata Anda akan cepat lelah mencari pasangan kurung penutupnya. Kita wajib mengaktifkan <strong>Flutter UI Guides</strong> (garis putus-putus vertikal dan horizontal yang menghubungkan parent dan child) serta <strong>Bracket Pair Colorization</strong> (garis pembatas blok berwarna-warni).
  </p>
  <p>
    Tekan <code>Ctrl + Shift + P</code> di VS Code, ketik <strong>Preferences: Open User Settings (JSON)</strong>, lalu salin dan tempelkan konfigurasi standar industri berikut:
  </p>
  <pre class="code-block">{
  // 1. Garis Panduan Pohon Widget Flutter (Horizontal & Vertikal)
  "dart.previewFlutterUiGuides": true,
  "dart.closingLabels": true,

  // 2. Garis Pembatas Blok Kode Berwarna & Indentasi Rapi
  "editor.bracketPairColorization.enabled": true,
  "editor.guides.bracketPairs": "active",
  "editor.guides.indentation": true,
  "editor.rulers": [80, 120],

  // 3. Otomatis Merapikan Kode Saat Simpan (Ctrl + S)
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "Dart-Code.dart-code",

  // 4. Pengaturan Garis Terminal Terintegrasi
  "terminal.integrated.fontSize": 13,
  "terminal.integrated.lineHeight": 1.25,
  "terminal.integrated.cursorBlinking": true,
  "terminal.integrated.cursorStyle": "line",

  // 5. Pengaturan Khusus Bahasa Dart
  "[dart]": {
    "editor.formatOnSave": true,
    "editor.formatOnType": true,
    "editor.selectionHighlight": false,
    "editor.suggest.snippetsPreventQuickSuggestions": false
  }
}</pre>

  <p class="no-indent" style="margin-top: 10pt;">
    <strong>C. Menyiapkan Terminal Terintegrasi VS Code & Shortcut Mobile:</strong>
  </p>
  <p>
    Tekan tombol <code>Ctrl + `</code> (tombol Backtick di sebelah angka 1 keyboard) untuk memunculkan panel terminal terintegrasi di bagian bawah editor. Panel ini memungkinkan Anda menjalankan perintah <code>flutter run</code> berdampingan langsung dengan jendela koding Anda tanpa perlu berganti-ganti aplikasi.
  </p>
  <p>
    Ketika perintah <code>flutter run</code> aktif di terminal terintegrasi, Anda tidak perlu mengetik ulang perintah setiap kali mengedit kode. Cukup tekan tombol pintas berikut langsung di jendela terminal:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Tombol 'r' (Hot Reload):</strong> Memperbarui antarmuka aplikasi dalam hitungan milidetik (~300ms) tanpa membuang state data atau input yang sedang Anda ketik di layar formulir.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Tombol 'R' (Hot Restart):</strong> Mereset state aplikasi dari nol dalam 1–2 detik, sangat berguna jika Anda mengubah method initState() atau konstruktor widget.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Tombol 'p' (Debug Paint):</strong> Mengaktifkan garis pemandu layout, margin, padding, dan constraint box berwarna cerah langsung di layar ponsel Anda untuk memeriksa kerapian tata letak.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Tombol 'o' (Toggle OS):</strong> Beralih simulasi antarmuka antara sistem operasi Android (Material Design) dan iOS (Cupertino).</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span><strong>Tombol 'q' (Quit):</strong> Menghentikan sesi pengetesan dan menutup aplikasi di perangkat secara aman.</span></p>
<h3 id="sub1_7" class="subbab">1.7 Menyiapkan Mesin Pengujian: Emulator Android vs HP Fisik</h3>
  <p>
    Untuk melihat aplikasi yang Anda bangun secara nyata, Anda memiliki dua opsi:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Emulator Android (Virtual Device):</strong> Buka Android Studio, pilih menu <em>Device Manager</em>, klik <em>Create Device</em> (misal: Pixel 7), unduh system image Android terbaru, lalu nyalakan tombol play segitiga hijau. Membutuhkan RAM laptop sekitar 2–4 GB.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Ponsel Fisik Android Asli (Sangat Direkomendasikan untuk Laptop Ringan!):</strong> Jika laptop Anda memiliki RAM 8 GB, hindari menggunakan emulator. Gunakan HP Android fisik Anda! Buka <em>Pengaturan HP ──► Tentang Ponsel ──► Ketuk 'Nomor Bentukan' sebanyak 7 kali berturut-turut</em> hingga muncul tulisan pengembang aktif. Lalu masuk ke <em>Opsi Pengembang ──► Aktifkan Debugging USB</em>. Sambungkan HP ke laptop dengan kabel data. Layar laptop Anda akan tetap dingin dan aplikasi berjalan 100% mulus 120 FPS di tangan Anda!</span></p>

  <h3 id="sub1_8" class="subbab">1.8 Diagnosis Sistem dengan flutter doctor</h3>
  <p>
    Buka terminal atau PowerShell baru, lalu panggil dokter pemeriksa kesehatan sistem:
  </p>
  <pre class="code-block">flutter doctor -v</pre>
  <p>
    Jika ada lisensi Android yang belum disetujui, jalankan perintah persetujuan resmi:
  </p>
  <pre class="code-block">flutter doctor --android-licenses</pre>
  <p>
    Ketik <code>y</code> lalu tekan <code>Enter</code> untuk seluruh klausul lisensi. Saat semua baris menunjukkan centang hijau <code>[✓]</code>, mesin Anda telah siap beraksi!
  </p>

  <h3 id="sub1_9" class="subbab">1.9 Menjalankan Program Pertama: flutter create & Hot Reload</h3>
  <p>
    Mari ciptakan proyek perdana Anda di terminal:
  </p>
  <pre class="code-block">flutter create aplikasi_magang_pertamaku
cd aplikasi_magang_pertamaku
flutter run</pre>
  <p>
    Dalam beberapa detik, aplikasi Flutter resmi akan terpasang di layar ponselmu. Buka berkas <code>lib/main.dart</code>, ubah warna atau judulnya, lalu tekan huruf <code>r</code> di terminal. Inilah sihir <strong>Hot Reload</strong>: antarmuka berubah seketika dalam waktu 0.3 detik tanpa mengulang aplikasi dari awal!
  </p>

  <h3 id="sub1_10" class="subbab">1.10 Misi Magang 1: Merakit Kartu Identitas Digital Magang</h3>
  <p>
    Tantangan pertamamu adalah merakit antarmuka kartu nama digital (Intern ID Badge) yang memadukan Container berbayang lembut dan ikon lencana resmi:
  </p>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const InternBadgeApp());

class InternBadgeApp extends StatelessWidget {
  const InternBadgeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: const Color(0xFFF0F4F8),
        body: Center(
          child: Container(
            padding: const EdgeInsets.all(24.0),
            margin: const EdgeInsets.symmetric(horizontal: 24.0),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(16.0),
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withOpacity(0.08),
                  blurRadius: 15,
                  offset: const Offset(0, 5),
                ),
              ],
            ),
            child: const Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Icon(Icons.badge_rounded, size: 54, color: Color(0xFF02569B)),
                SizedBox(height: 12),
                Text(
                  'ALFIANSYAH',
                  style: TextStyle(fontSize: 20, fontWeight: FontWeight.w800, color: Color(0xFF1E293B)),
                ),
                SizedBox(height: 4),
                Text(
                  'Front-End Mobile Intern',
                  style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: Color(0xFF02569B)),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Di bab pembuka ini, kita telah memahami filosofi deklaratif Flutter dan mempersiapkan perlengkapan tempur mobile engineering. Kita memasang Flutter SDK di Linux maupun Windows, mengatur variabel lingkungan PATH, mengonfigurasi VS Code dengan garis panduan widget pohon UI dan auto-format, serta menyiapkan perangkat uji coba fisik via USB Debugging. Perintah sakral <code>flutter doctor</code> memastikan seluruh perkakas bekerja harmonis.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Jalankan <code>flutter doctor -v</code> di terminal Anda dan pastikan seluruh komponen utama bertanda centang hijau.</li>
    <li>Buka berkas <code>settings.json</code> di VS Code dan pastikan opsi <code>dart.previewFlutterUiGuides</code> bernilai <code>true</code>.</li>
    <li>Buatlah proyek baru dengan nama <code>halo_magang</code> menggunakan perintah <code>flutter create</code>, jalankan di ponsel fisik, lalu ubah teks nama kartu dengan nama Anda sendiri menggunakan Hot Reload.</li>
  </ol>

  <!-- ==============================================================
       BAB 2: KERANGKA RUMAH APLIKASI: SCAFFOLD & SAFEAREA
       ============================================================== -->
  <div id="bab2" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 2</div>
    </div>
    <div class="chapter-title-text">Kerangka Rumah Aplikasi: Scaffold dan SafeArea</div>
  </div>

  <p>
    Setiap bangunan kokoh membutuhkan tiang pancang, atap, dan pembagian ruangan yang jelas. Dalam arsitektur antarmuka mobile, menyusun elemen di atas layar kosong tanpa struktur baku akan menghasilkan tampilan yang kacau. Di bab ini, kita akan membedah widget pondasi yang menjadi standar industri aplikasi mobile: Scaffold dan malaikat pelindung SafeArea.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab2_scaffold_blueprint.jpg" alt="Cetak Biru Scaffold dan SafeArea">
    <div class="book-caption">GAMBAR : Cetak biru arsitektur Scaffold: AppBar sebagai atap, Body sebagai ruang utama, FAB sebagai aksi utama, dan SafeArea pelindung notch.</div>
  </div>

  <h3 id="sub2_1" class="subbab">2.1 Menjinakkan Poni Layar dengan SafeArea</h3>
  <p>
    Smartphone modern tidak lagi memiliki layar persegi datar polos. Kamera depan berbentuk poni (notch), pulau dinamis (Dynamic Island), kamera lubang jarum (punch-hole), serta bilah navigasi gesek di bagian bawah sering kali menabrak tulisan aplikasi jika kita tidak waspada.
  </p>
  <p>
    Widget <strong>SafeArea</strong> bertindak sebagai pengukur keselamatan otomatis. Dia mendeteksi letak kamera fisik perangkat pengguna dan mendorong seluruh konten anak ke dalam zona aman yang bebas hambatan.
  </p>

  <h3 id="sub2_2" class="subbab">2.2 Rangka Gedung Bertingkat: Anatomi Scaffold</h3>
  <p class="no-indent">
    Widget <strong>Scaffold</strong> adalah cetak biru rumah aplikasi yang menyediakan slot terstandarisasi:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>appBar:</strong> Atap header untuk menampilkan judul halaman dan menu aksi.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>body:</strong> Ruang utama tempat 90% waktu Anda dihabiskan untuk merakit konten tampilan.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>floatingActionButton (FAB):</strong> Tombol bulat melayang yang menjadi pusat aksi terpenting di halaman.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>bottomNavigationBar:</strong> Lantai navigasi jempol untuk berpindah antar menu utama aplikasi.</span></p>

  <h3 id="sub2_3" class="subbab">2.3 Slot Arsitektur: AppBar, Body, FAB, dan BottomNavigationBar</h3>
  <p>
    Setiap slot pada Scaffold memiliki peran fungsional yang telah diuji oleh pakar UI/UX dunia. Menggunakan Scaffold memastikan antarmuka Anda mengikuti konvensi desain Material 3 yang disukai jutaan pengguna ponsel.
  </p>

  <h3 id="sub2_4" class="subbab">2.4 Misi Magang 2: Merancang Halaman Depan Artisan Coffee House</h3>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const CoffeeApp());

class CoffeeApp extends StatelessWidget {
  const CoffeeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: const Color(0xFFFDFBF7),
        appBar: AppBar(
          backgroundColor: Colors.transparent,
          elevation: 0,
          title: const Text('Artisan Coffee House', style: TextStyle(color: Color(0xFF3E2723), fontWeight: FontWeight.bold)),
          actions: [
            IconButton(icon: const Icon(Icons.shopping_bag_outlined, color: Color(0xFF3E2723)), onPressed: () {}),
          ],
        ),
        body: const SafeArea(
          child: Padding(
            padding: EdgeInsets.all(16.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('Pilihan Kopi Hari Ini ☕', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: Color(0xFF3E2723))),
                SizedBox(height: 8),
                Text('Nikmati seduhan biji Arabica lokal pilihan barista magang.', style: TextStyle(color: Color(0xFF8C7A6B))),
              ],
            ),
          ),
        ),
        floatingActionButton: FloatingActionButton(
          backgroundColor: const Color(0xFF6F4E37),
          onPressed: () {},
          child: const Icon(Icons.add, color: Colors.white),
        ),
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Scaffold adalah tulang punggung struktur halaman mobile. Dengan memadukan AppBar, Body, Floating Action Button, dan perlindungan SafeArea, antarmuka aplikasi terhindar dari tabrakan fisik notch layar dan terlihat profesional.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Tambahkan widget <code>bottomNavigationBar</code> dengan dua item navigasi: "Beranda" dan "Pesanan".</li>
    <li>Bungkus teks sapaan di dalam <code>body</code> dengan widget kartu <code>Container</code> berwarna krem lembut.</li>
  </ol>

  <!-- ==============================================================
       BAB 3: FONDASI LAYOUT 1 DIMENSI: ROW & COLUMN
       ============================================================== -->
  <div id="bab3" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 3</div>
    </div>
    <div class="chapter-title-text">Fondasi Layout 1 Dimensi: Keajaiban Row dan Column</div>
  </div>

  <p>
    Semua antarmuka aplikasi di muka bumi, mulai dari timeline media sosial hingga menu checkout e-commerce, pada dasarnya hanyalah kumpulan kotak yang berbaris ke samping atau bertumpuk ke bawah. Di bab ini, kita akan menguasai dua sumbu sakral Flutter: Row dan Column.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab3_row_column.jpg" alt="Fondasi Row dan Column">
    <div class="book-caption">GAMBAR : Tata letak 1 dimensi: Komparasi sumbu utama Row (horizontal) vs Column (vertikal) serta pencegahan garis belang overflow dengan Expanded.</div>
  </div>

  <h3 id="sub3_1" class="subbab">3.1 Navigasi Dua Sumbu: MainAxis vs CrossAxis</h3>
  <p class="no-indent">
    Banyak pengembang pemula tersesat ketika mengatur posisi tombol. Kuncinya ada pada kompas dua sumbu:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Pada Row (Baris Horizontal):</strong> Sumbu utamanya (MainAxis) bergerak dari kiri ke kanan. Sumbu silangnya (CrossAxis) tegak lurus dari atas ke bawah.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Pada Column (Kolom Vertikal):</strong> Sumbu utamanya (MainAxis) mengalir dari atas ke bawah. Sumbu silangnya (CrossAxis) membentang dari kiri ke kanan.</span></p>

  <h3 id="sub3_2" class="subbab">3.2 Menjinakkan Garis Belang Kuning-Hitam (RenderFlex Overflow)</h3>
  <p>
    Pernahkah layar Anda memunculkan garis belang kuning-hitam menyeramkan bertuliskan <em>"A RenderFlex overflowed by X pixels"</em>? Itu terjadi saat anak di dalam Row meminta ruang melebihi lebar fisik layar ponsel!
  </p>
  <p>
    Penyelamatnya adalah widget <strong>Expanded</strong>. Widget ini memberi instruksi pada teks atau elemen: <em>"Gunakan sisa ruang yang tersedia saja secara fleksibel, dan lipatlah baris tulisanmu ke bawah jika ruang tidak cukup!"</em>
  </p>

  <h3 id="sub3_3" class="subbab">3.3 Pasukan Penyelamat: Expanded, Flexible, dan Spacer</h3>
  <p>
    Gunakan <code>Spacer()</code> untuk mendorong dua elemen ke kutub berlawanan, dan gunakan <code>Expanded</code> untuk membagi ruang layar secara proporsional.
  </p>

  <h3 id="sub3_4" class="subbab">3.4 Misi Magang 3: Membangun Kartu Statistik Profil Pengguna</h3>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const StatCardApp());

class StatCardApp extends StatelessWidget {
  const StatCardApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: const Color(0xFFF1F5F9),
        body: Center(
          child: Container(
            margin: const EdgeInsets.all(20),
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(20),
              boxShadow: [BoxShadow(color: Colors.black.withOpacity(0.05), blurRadius: 15)],
            ),
            child: Row(
              children: [
                _buildItem('Postingan', '124'),
                Container(height: 30, width: 1, color: Colors.grey.shade300),
                _buildItem('Pengikut', '12.4k'),
                Container(height: 30, width: 1, color: Colors.grey.shade300),
                _buildItem('Mengikuti', '350'),
              ],
            ),
          ),
        ),
      ),
    );
  }

  static Widget _buildItem(String label, String value) {
    return Expanded(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(value, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
          const SizedBox(height: 4),
          Text(label, style: const TextStyle(fontSize: 12, color: Colors.grey)),
        ],
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Row mengatur elemen horizontal dan Column mengatur elemen vertikal. Penggunaan properti MainAxisAlignment dan CrossAxisAlignment menentukan perataan elemen. Membungkus elemen dengan Expanded dan Spacer adalah obat mujarab menyembuhkan overflow selamanya.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Tambahkan baris baru di atas statistik yang menampilkan foto profil lingkaran dan nama pengguna.</li>
    <li>Gunakan <code>Spacer()</code> di dalam Row untuk memisahkan nama profil di sebelah kiri dan tombol "Edit" di sebelah kanan.</li>
  </ol>

  <!-- ==============================================================
       BAB 4: KOTAK AJAIB & DUNIA BERLAPIS: CONTAINER & STACK
       ============================================================== -->
  <div id="bab4" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 4</div>
    </div>
    <div class="chapter-title-text">Kotak Ajaib & Dunia Berlapis: Container dan Stack</div>
  </div>

  <p>
    Bagaimana jika kita ingin menaruh badge diskon menempel di pojok atas foto produk, atau menaruh nomor kartu di atas latar belakang kartu kredit yang berkilau? Kita membutuhkan pemahaman tata letak tiga dimensi sumbu Z: perpaduan Container dan Stack.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab4_container_stack.jpg" alt="Container Box Model dan Stack 3D">
    <div class="book-caption">GAMBAR : Anatomi Box Model Container (Margin, Border, Padding, Konten) dan sistem tumpukan 3D sumbu Z dengan Stack & Positioned.</div>
  </div>

  <h3 id="sub4_1" class="subbab">4.1 Wadah Serbaguna: Box Model Container</h3>
  <p>
    Container adalah pisau lipat serbaguna di Flutter. Ia memiliki struktur Box Model: Margin (jarak ke tetangga luar), Border (tepian garis pembatas), Padding (jarak dinding dalam ke isi konten), serta dekorasi warna gradien dan bayangan halus.
  </p>

  <h3 id="sub4_2" class="subbab">4.2 Seni Mendekorasi Kartu dengan BoxDecoration</h3>
  <p>
    Gunakan <code>BoxDecoration</code> untuk memberikan lengkungan sudut modern (<code>borderRadius</code>), bayangan jatuh lembut (<code>boxShadow</code>), dan gradien warna metalik.
  </p>

  <h3 id="sub4_3" class="subbab">4.3 Menata Lapisan Tiga Dimensi: Stack dan Positioned</h3>
  <p>
    Widget <strong>Stack</strong> menumpuk anak-anaknya dari bawah ke atas layaknya lapisan kue tart. Untuk mengunci posisi suatu elemen secara presisi di atas tumpukan tersebut, kita membungkusnya dengan widget <strong>Positioned</strong>.
  </p>

  <h3 id="sub4_4" class="subbab">4.4 Misi Magang 4: Merancang Kartu Kredit Digital Neumorphic</h3>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const CardDemoApp());

class CardDemoApp extends StatelessWidget {
  const CardDemoApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: const Color(0xFF0F172A),
        body: Center(
          child: Container(
            width: 320,
            height: 190,
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(20),
              gradient: const LinearGradient(
                colors: [Color(0xFF1E3A8A), Color(0xFF3B82F6)],
                begin: Alignment.topLeft,
                end: Alignment.bottomRight,
              ),
              boxShadow: [BoxShadow(color: const Color(0xFF3B82F6).withOpacity(0.3), blurRadius: 20, offset: const Offset(0, 10))],
            ),
            child: Stack(
              children: [
                Positioned(
                  top: 20,
                  left: 20,
                  child: Container(
                    width: 40,
                    height: 28,
                    decoration: BoxDecoration(color: const Color(0xFFEAB308), borderRadius: BorderRadius.circular(6)),
                    child: const Icon(Icons.nfc, color: Color(0xFF713F12), size: 18),
                  ),
                ),
                const Positioned(
                  top: 22,
                  right: 20,
                  child: Text('ACTIVE CARD', style: TextStyle(color: Colors.white70, fontSize: 10, fontWeight: FontWeight.bold, letterSpacing: 1.2)),
                ),
                const Positioned(
                  bottom: 50,
                  left: 20,
                  child: Text('4532 •••• •••• 8829', style: TextStyle(color: Colors.white, fontSize: 18, letterSpacing: 2, fontFamily: 'monospace')),
                ),
                const Positioned(
                  bottom: 20,
                  left: 20,
                  child: Text('ALFIANSYAH', style: TextStyle(color: Colors.white70, fontSize: 12, fontWeight: FontWeight.bold)),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Container mengatur dimensi, margin, padding, dan dekorasi visual kotak. Stack menumpuk elemen di sumbu kedalaman Z, dan Positioned mengunci posisi koordinat elemen di atas lapisan tersebut.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Tambahkan ornamen lingkaran dekorasi transparan di latar belakang kartu menggunakan Positioned koordinat negatif dan ClipRRect.</li>
    <li>Tambahkan teks tanggal kedaluwarsa kartu di pojok kanan bawah.</li>
  </ol>

  <!-- ==============================================================
       BAB 5: MENJINAKKAN KONTEN PANJANG: LISTVIEW & GRIDVIEW
       ============================================================== -->
  <div id="bab5" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 5</div>
    </div>
    <div class="chapter-title-text">Menjinakkan Konten Panjang: ListView dan GridView</div>
  </div>

  <p>
    Bagaimana aplikasi media sosial atau e-commerce menampilkan ribuan riwayat transaksi tanpa membuat smartphone pengguna kehabisan memori RAM? Di bab ini, kita akan mempelajari rahasia virtualisasi daftar bergulir di Flutter.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab5_listview_virtualization.jpg" alt="Virtualisasi ListView Memori">
    <div class="book-caption">GAMBAR : Efisiensi memori: Column statis yang membebani RAM vs virtualisasi ListView.builder yang memuat data secara cerdas saat bergulir.</div>
  </div>

  <h3 id="sub5_1" class="subbab">5.1 Mengapa Column Biasa Menyerah pada Konten Panjang?</h3>
  <p>
    Widget Column biasa memuat seluruh anak-anaknya ke memori RAM sekaligus, meskipun item tersebut berada jauh di bawah layar. Jika data berjumlah 5.000 barang, aplikasi akan seketika membeku atau mengalami crash!
  </p>

  <h3 id="sub5_2" class="subbab">5.2 Rahasia Virtualisasi: ListView.builder untuk Ribuan Data</h3>
  <p>
    Widget <strong>ListView.builder</strong> bekerja layaknya ban berjalan pabrik cerdas: ia <em>hanya merakit item yang sedang terlihat di layar ponsel pengguna</em>. Saat item tergulir ke luar layar, memorinya didaur ulang seketika.
  </p>

  <h3 id="sub5_3" class="subbab">5.3 Menata Etalase Produk E-Commerce dengan GridView</h3>
  <p>
    Gunakan <code>GridView.builder</code> dengan <code>SliverGridDelegateWithFixedCrossAxisCount</code> untuk menyusun etalase produk 2 kolom atau lebih secara proporsional.
  </p>

  <h3 id="sub5_4" class="subbab">5.4 Misi Magang 5: Merakit Halaman Menu Restoran & Katalog</h3>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const MenuCatalogApp());

class MenuCatalogApp extends StatelessWidget {
  const MenuCatalogApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        appBar: AppBar(title: const Text('Katalog Kuliner'), backgroundColor: Colors.white, foregroundColor: Colors.black),
        body: ListView.separated(
          padding: const EdgeInsets.all(16),
          itemCount: 20,
          separatorBuilder: (context, index) => const Divider(),
          itemBuilder: (context, index) {
            return ListTile(
              leading: const CircleAvatar(backgroundColor: Color(0xFFFFE4E6), child: Icon(Icons.lunch_dining, color: Color(0xFFE11D48))),
              title: Text('Wagyu Burger Deluxe #$index', style: const TextStyle(fontWeight: FontWeight.bold)),
              subtitle: const Text('Burger daging lezat dengan saus truffle'),
              trailing: const Text('Rp 65.000', style: TextStyle(fontWeight: FontWeight.bold, color: Color(0xFF02569B))),
            );
          },
        ),
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    ListView.builder menghemat memori RAM dengan prinsip lazy loading. Untuk tata letak etalase dua kolom, GridView.builder adalah pilihan mutlak dengan mengatur rasio childAspectRatio.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Ubahlah ListView di atas menjadi <code>GridView.builder</code> dengan 2 kolom produk.</li>
    <li>Tambahkan daftar filter kategori horizontal di bagian atas daftar menu.</li>
  </ol>

  <!-- ==============================================================
       BAB 6: TIPOGRAFI, WARNA, & GAMBAR
       ============================================================== -->
  <div id="bab6" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 6</div>
    </div>
    <div class="chapter-title-text">Jiwa dari Desain: Tipografi, Warna, dan Gambar</div>
  </div>

  <p>
    Aplikasi yang fungsional tetapi buruk rupa akan segera ditinggalkan pengguna. Di bab ini, kita mempelajari tiga pilar estetika front-end mobile: hirarki tipografi, skema warna Material Design 3, serta penanganan gambar jaringan dengan aman.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab6_design_system.jpg" alt="Sistem Desain Tipografi dan Warna">
    <div class="book-caption">GAMBAR : Tiga pilar visual desain: Skala hirarki tipografi, palet warna Material 3, serta penanganan gambar jaringan dengan error fallback.</div>
  </div>

  <h3 id="sub6_1" class="subbab">6.1 Hirarki Tipografi: Mengarahkan Pandangan Pengguna</h3>
  <p>
    Tipografi bukan sekadar memilih font. Di dunia industri, tipografi adalah alat pemandu mata pengguna. Gunakan skala Display untuk judul hero, Title untuk judul kartu, dan Body untuk kenyamanan membaca teks panjang.
  </p>

  <h3 id="sub6_2" class="subbab">6.2 Palet Warna Harmonis Material Design 3</h3>
  <p>
    Gunakan <code>ColorScheme.fromSeed()</code> untuk menghasilkan turunan palet warna primer, sekunder, dan tersier yang saling melengkapi secara otomatis.
  </p>

  <h3 id="sub6_3" class="subbab">6.3 Menangani Gambar Nyata: Loading State & Error Handling</h3>
  <p>
    Di lingkungan produksi, koneksi internet pengguna bisa terputus di tengah jalan. Seorang insinyur wajib menyertakan <code>loadingBuilder</code> dan <code>errorBuilder</code> agar layar tidak menampilkan pesan error merah:
  </p>
  <pre class="code-block">Image.network(
  'https://images.unsplash.com/photo-1542291026-7eec264c27ff',
  fit: BoxFit.cover,
  errorBuilder: (context, error, stackTrace) => const Icon(Icons.broken_image, size: 40),
)</pre>

  <h3 id="sub6_4" class="subbab">6.4 Misi Magang 6: Merancang Banner Majalah Tren Teknologi</h3>
  <p>
    Padukan foto beresolusi tinggi dengan lapisan gradien hitam transparan (dark vignette) di dalam Stack agar tipografi artikel tetap kontras dan nyaman dibaca.
  </p>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Tipografi yang harmonis, palet warna Material 3 yang konsisten, dan penanganan gambar jaringan yang aman adalah pondasi aplikasi berkualitas percetakan industri.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Buatlah kartu berita editorial majalah dengan gradien hitam di atas foto agar teks putih terbaca jelas.</li>
    <li>Terapkan font custom dari pustaka <code>google_fonts</code> ke dalam proyek Anda.</li>
  </ol>

  <!-- ==============================================================
       BAB 7: INTERAKTIVITAS: STATEFULWIDGET & GESTURES
       ============================================================== -->
  <div id="bab7" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 7</div>
    </div>
    <div class="chapter-title-text">Menghidupkan Layar: StatefulWidget dan Gestur</div>
  </div>

  <p>
    Hingga saat ini, semua antarmuka yang kita buat seperti patung museum: indah tetapi diam saat disentuh. Sekarang saatnya mengubah patung tersebut menjadi makhluk hidup yang bereaksi lincah terhadap sentuhan jari pengguna.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab7_stateful_lifecycle.jpg" alt="Interaktivitas StatefulWidget">
    <div class="book-caption">GAMBAR : Perbandingan perilaku StatelessWidget yang statis seperti patung lilin vs reaktivitas dinamis StatefulWidget melalui setState().</div>
  </div>

  <h3 id="sub7_1" class="subbab">7.1 Memahami State: Patung Lilin vs Robot Bernapas</h3>
  <p>
    StatelessWidget digunakan jika konten di layar tidak pernah berubah sejak pertama kali dimuat. Sebaliknya, jika ada angka atau warna yang berubah saat diklik, gunakan StatefulWidget.
  </p>

  <h3 id="sub7_2" class="subbab">7.2 Ritual Sakral setState() dan Re-render Layar</h3>
  <p>
    Di dalam <strong>StatefulWidget</strong>, saat data variabel berubah, kita wajib memanggil fungsi <code>setState(() { ... })</code>. Fungsi ini bertindak sebagai bel pemanggil yang memberi tahu mesin Flutter untuk melukis ulang bagian widget yang terpengaruh saja tanpa lag.
  </p>

  <h3 id="sub7_3" class="subbab">7.3 Merasakan Sentuhan: InkWell vs GestureDetector</h3>
  <p>
    Gunakan <code>InkWell</code> jika menginginkan efek visual riak air (ripple effect) material saat tombol diketuk, dan gunakan <code>GestureDetector</code> untuk mendeteksi gestur seret atau cubit zoom.
  </p>

  <h3 id="sub7_4" class="subbab">7.4 Misi Magang 7: Tombol Like Reaktif & Counter Belanja</h3>
  <pre class="code-block">import 'package:flutter/material.dart';

void main() => runApp(const LikeDemoApp());

class LikeDemoApp extends StatefulWidget {
  const LikeDemoApp({super.key});

  @override
  State<LikeDemoApp> createState() => _LikeDemoAppState();
}

class _LikeDemoAppState extends State<LikeDemoApp> {
  bool _isLiked = false;
  int _counter = 1;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        body: Center(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              IconButton(
                iconSize: 48,
                icon: Icon(_isLiked ? Icons.favorite : Icons.favorite_border, color: _isLiked ? Colors.red : Colors.grey),
                onPressed: () => setState(() => _isLiked = !_isLiked),
              ),
              const SizedBox(height: 12),
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  IconButton(icon: const Icon(Icons.remove), onPressed: _counter > 1 ? () => setState(() => _counter--) : null),
                  Text('$_counter porsi', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                  IconButton(icon: const Icon(Icons.add), onPressed: () => setState(() => _counter++)),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}</pre>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    StatelessWidget digunakan untuk tampilan statis yang tidak pernah berubah, sedangkan StatefulWidget digunakan untuk komponen dinamis yang bereaksi terhadap gestur sentuhan pengguna melalui setState().
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Kembangkan counter di atas untuk menghitung kalkulasi total harga pesanan secara otomatis saat tombol tambah diklik.</li>
    <li>Gunakan widget <code>InkWell</code> untuk memunculkan efek riak air material saat kartu diketuk.</li>
  </ol>

  <!-- ==============================================================
       BAB 8: FORMULIR INPUT & VALIDASI ELEGAN
       ============================================================== -->
  <div id="bab8" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 8</div>
    </div>
    <div class="chapter-title-text">Pintu Gerbang Informasi: Formulir & Validasi Elegan</div>
  </div>

  <p>
    Formulir adalah tempat bertemunya manusia dengan aplikasi. Di bab ini, kita belajar membangun kotak input teks modern dengan controller, manajemen memori anti bocor, dan validasi data pengguna secara real-time.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab8_form_validation.jpg" alt="Formulir dan Validasi Input">
    <div class="book-caption">GAMBAR : Anatomi formulir digital yang ramah: Resepsionis verifikasi paspor, controller input, dan indikator validasi real-time.</div>
  </div>

  <h3 id="sub8_1" class="subbab">8.1 Juru Tulis Kotak Teks: TextEditingController & FocusNode</h3>
  <p>
    <code>TextEditingController</code> bertindak sebagai juru tulis yang mendengarkan ketikan pengguna. Wajib diingat: setiap controller yang dibuat di dalam StatefulWidget <em>wajib dimusnahkan</em> pada metode <code>dispose()</code> demi mencegah kebocoran memori RAM smartphone!
  </p>

  <h3 id="sub8_2" class="subbab">8.2 Dekorasi Input yang Memanjakan Mata (InputDecoration)</h3>
  <p>
    Gunakan <code>InputDecoration</code> dengan ikon pembuka (prefixIcon), tombol intip sandi (suffixIcon), teks petunjuk (hintText), dan batas sudut melengkung halus.
  </p>

  <h3 id="sub8_3" class="subbab">8.3 Misi Magang 8: Halaman Masuk Akun dengan Toggle Password</h3>
  <p>
    Bangunlah form pendaftaran yang memvalidasi keberadaan karakter '@' pada email dan panjang minimal 6 digit pada kata sandi.
  </p>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Formulir di Flutter dikelola menggunakan GlobalKey&lt;FormState&gt;, TextFormField, dan TextEditingController. Validasi live melindungi integritas data masukan pengguna.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Buatlah halaman login lengkap dengan validasi format email harus mengandung karakter '@'.</li>
    <li>Tambahkan fitur intip kata sandi (toggle show/hide password) menggunakan ikon mata pada suffixIcon.</li>
  </ol>

  <!-- ==============================================================
       BAB 9: LAYOUT RESPONSIF & ADAPTIF
       ============================================================== -->
  <div id="bab9" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 9</div>
    </div>
    <div class="chapter-title-text">Satu Kode Semua Layar: Layout Responsif & Adaptif</div>
  </div>

  <p>
    Aplikasi mobile masa kini tidak hanya berjalan di satu ukuran handphone. Dari ponsel kecil berlayar sempit hingga tablet berlayar lebar, kode yang kita tulis harus mengalir lincah menyesuaikan wadah layarnya layaknya filosofi air Bruce Lee.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab9_responsive_layout.jpg" alt="Layout Responsif Multi Perangkat">
    <div class="book-caption">GAMBAR : Filosofi air Bruce Lee dalam desain responsif: Tampilan 1 kolom ponsel cerdas yang mengembang luwes menjadi 2 kolom di tablet.</div>
  </div>

  <h3 id="sub9_1" class="subbab">9.1 Filosofi Air Bruce Lee: Mengalir Menemui Wadah</h3>
  <p>
    Jika air dituangkan ke dalam cangkir, ia menjadi cangkir. Jika dituangkan ke dalam teko, ia menjadi teko. Layout Flutter Anda harus mampu menjadi satu kolom vertikal di ponsel dan mengembang menjadi dua kolom berdampingan di tablet.
  </p>

  <h3 id="sub9_2" class="subbab">9.2 Mengukur Layar dengan MediaQuery vs LayoutBuilder</h3>
  <p>
    <code>MediaQuery</code> membaca seluruh dimensi kaca ponsel pengguna, sementara <code>LayoutBuilder</code> memberikan informasi batasan ruang (constraints) yang diwariskan oleh widget parent pembungkusnya.
  </p>

  <h3 id="sub9_3" class="subbab">9.3 Mengatasi Baris Berdesakan dengan Widget Wrap</h3>
  <p>
    Gunakan <code>Wrap</code> sebagai pengganti Row untuk deretan tag keahlian agar otomatis melipat ke baris baru saat layar menyempit tanpa menimbulkan overflow.
  </p>

  <h3 id="sub9_4" class="subbab">9.4 Misi Magang 9: Dashboard Analitik Multi-Perangkat (HP & Tablet)</h3>
  <p>
    Rancanglah antarmuka dashboard analitik kinerja aplikasi yang otomatis berubah layout saat orientasi layar diputar landscape.
  </p>

  <div class="section-summary-title">Ringkasan Bab</div>
  <p>
    Desain responsif dicapai dengan mendeteksi lebar layar dan mengalihkan tata letak dari 1 kolom vertikal menjadi multi-kolom horizontal secara adaptif.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Gunakan widget <code>Wrap</code> untuk menyusun tag keahlian magang agar otomatis melipat ke baris baru saat layar menyempit.</li>
    <li>Ujilah aplikasi di emulator mode landscape dan portrait untuk memastikan tidak ada overflow.</li>
  </ol>

  <!-- ==============================================================
       BAB 10: ANIMASI MIKRO & CAPSTONE PROJECT
       ============================================================== -->
  <div id="bab10" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 10</div>
    </div>
    <div class="chapter-title-text">Karya Akhir: Animasi Mikro & Proyek Capstone</div>
  </div>

  <p>
    Selamat atas pencapaian luar biasa Anda hingga di bab puncak ini. Sebagai penutup perjalanan magang Anda, kita akan menambahkan sentuhan bumbu rahasia kelas dunia: animasi mikro halus dan transisi Hero melintasi layar pada aplikasi Capstone "BiteGo Gourmet Delivery".
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab10_micro_animations.jpg" alt="Animasi Mikro dan Hero Transition">
    <div class="book-caption">GAMBAR : Bumbu rahasia animasi mikro dan efek gambar terbang Hero widget melintasi dua layar tanpa rumus matematika rumit.</div>
  </div>

  <h3 id="sub10_1" class="subbab">10.1 Bumbu Rahasia Chef: Animasi Halus Tanpa Pusing</h3>
  <p>
    Gunakan <code>AnimatedContainer</code> untuk membuat transisi perubahan ukuran dan warna yang elastis memanjakan mata hanya dengan mengatur durasi milidetik.
  </p>

  <h3 id="sub10_2" class="subbab">10.2 Keajaiban Gambar Terbang Melintasi Layar: Hero Widget</h3>
  <p>
    Dengan membungkus gambar pada layar katalog dan gambar pada layar detail makanan menggunakan widget <code>Hero</code> dengan tag pengenal yang kembar, Flutter secara otomatis menghitung kurva animasi perpindahan gambar 60 FPS yang memukau pengguna!
  </p>

  <h3 id="sub10_3" class="subbab">10.3 Capstone Project: Membangun Aplikasi BiteGo Gourmet Delivery</h3>
  <p>
    Aplikasi Capstone ini merangkum seluruh 10 bab: Scaffold, AppBar, Carousel Kategori horizontal, ListView vertikal, Hero transition, Sticky bottom bar, dan counter keranjang pesanan.
  </p>

  <h3 id="sub10_4" class="subbab">10.4 Panduan Evaluasi & Kelulusan Magang Front-End</h3>
  <p>
    Pastikan aplikasi Anda memenuhi kriteria Definition of Done (DoD): bebas pixel overflow, komponen modular, penanganan memori controller, dan interaksi sentuhan responsif.
  </p>

  <div class="section-summary-title">Ringkasan Bab & Kelulusan Magang</div>
  <p>
    Anda kini telah menguasai seluruh spektrum rekayasa front-end Flutter: dari pondasi mental model balok Lego, instalasi Linux & Windows, konfigurasi VS Code mobile profesional, tata letak 1D dan 3D, konten bergulir virtual, tipografi Material 3, formulir validasi, hingga animasi kelas industri.
  </p>

  <div class="section-summary-title">Latihan Mandiri Capstone:</div>
  <ol class="exercise-list">
    <li>Jalankan kode lengkap Capstone Project BiteGo yang ada di repositori proyek Anda.</li>
    <li>Tambahkan menu makanan baru favorit Anda dan sesuaikan tema warnanya.</li>
    <li>Demonstrasikan hasil aplikasi Anda kepada mentor dan tim engineering!</li>
  </ol>

</body>
</html>
"""


def get_pdf_page_count(pdf_path):
    res = subprocess.run(["pdfinfo", pdf_path], stdout=subprocess.PIPE, text=True, check=True)
    m = re.search(r"Pages:\s+(\d+)", res.stdout)
    return int(m.group(1)) if m else 50

def detect_heading_pages(pdf_path):
    page_patterns = [
        ("bab1", r"\bBAB\s+1\b"),
        ("sub1_1", "1.1 Mengapa Belajar"),
        ("sub1_2", "1.2 Cara Kerja Flutter"),
        ("sub1_3", "1.3 Spesifikasi Komputer"),
        ("sub1_4", "1.4 Panduan Instalasi di Linux"),
        ("sub1_5", "1.5 Panduan Instalasi di Microsoft Windows"),
        ("sub1_6", "1.6 Konfigurasi Visual Studio Code"),
        ("sub1_7", "1.7 Menyiapkan Mesin Pengujian"),
        ("sub1_8", "1.8 Diagnosis Sistem"),
        ("sub1_9", "1.9 Menjalankan Program Pertama"),
        ("sub1_10", "1.10 Misi Magang 1"),
        ("bab2", r"\bBAB\s+2\b"),
        ("sub2_1", "2.1 Menjinakkan Poni Layar"),
        ("sub2_2", "2.2 Rangka Gedung Bertingkat"),
        ("sub2_3", "2.3 Slot Arsitektur"),
        ("sub2_4", "2.4 Misi Magang 2"),
        ("bab3", r"\bBAB\s+3\b"),
        ("sub3_1", "3.1 Navigasi Dua Sumbu"),
        ("sub3_2", "3.2 Menjinakkan Garis Belang"),
        ("sub3_3", "3.3 Pasukan Penyelamat"),
        ("sub3_4", "3.4 Misi Magang 3"),
        ("bab4", r"\bBAB\s+4\b"),
        ("sub4_1", "4.1 Wadah Serbaguna"),
        ("sub4_2", "4.2 Seni Mendekorasi Kartu"),
        ("sub4_3", "4.3 Menata Lapisan Tiga Dimensi"),
        ("sub4_4", "4.4 Misi Magang 4"),
        ("bab5", r"\bBAB\s+5\b"),
        ("sub5_1", "5.1 Mengapa Column Biasa"),
        ("sub5_2", "5.2 Rahasia Virtualisasi"),
        ("sub5_3", "5.3 Menata Etalase Produk"),
        ("sub5_4", "5.4 Misi Magang 5"),
        ("bab6", r"\bBAB\s+6\b"),
        ("sub6_1", "6.1 Hirarki Tipografi"),
        ("sub6_2", "6.2 Palet Warna Harmonis"),
        ("sub6_3", "6.3 Menangani Gambar Nyata"),
        ("sub6_4", "6.4 Misi Magang 6"),
        ("bab7", r"\bBAB\s+7\b"),
        ("sub7_1", "7.1 Memahami State"),
        ("sub7_2", "7.2 Ritual Sakral setState"),
        ("sub7_3", "7.3 Merasakan Sentuhan"),
        ("sub7_4", "7.4 Misi Magang 7"),
        ("bab8", r"\bBAB\s+8\b"),
        ("sub8_1", "8.1 Juru Tulis Kotak Teks"),
        ("sub8_2", "8.2 Dekorasi Input"),
        ("sub8_3", "8.3 Misi Magang 8"),
        ("bab9", r"\bBAB\s+9\b"),
        ("sub9_1", "9.1 Filosofi Air Bruce Lee"),
        ("sub9_2", "9.2 Mengukur Layar dengan MediaQuery"),
        ("sub9_3", "9.3 Mengatasi Baris Berdesakan"),
        ("sub9_4", "9.4 Misi Magang 9"),
        ("bab10", r"\bBAB\s+10\b"),
        ("sub10_1", "10.1 Bumbu Rahasia Chef"),
        ("sub10_2", "10.2 Keajaiban Gambar Terbang"),
        ("sub10_3", "10.3 Capstone Project"),
        ("sub10_4", "10.4 Panduan Evaluasi"),
    ]
    total_pages = get_pdf_page_count(pdf_path)
    pages_text = {}
    for p in range(1, total_pages + 1):
        r = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), pdf_path, "-"], stdout=subprocess.PIPE, text=True)
        pages_text[p] = r.stdout

    # Deteksi halaman awal konten (setelah Daftar Isi selesai)
    content_start_page = 7
    for p in range(1, total_pages + 1):
        if "selamat datang di pos pemberangkatan pertama" in pages_text[p].lower():
            content_start_page = p
            break

    results = {}
    for tag, pattern in page_patterns:
        for p in range(content_start_page, total_pages + 1):
            txt = pages_text[p]
            if tag.startswith("bab"):
                if re.search(pattern, txt):
                    results[tag] = p
                    break
            else:
                if pattern.lower() in txt.lower():
                    results[tag] = p
                    break
    return results

def update_toc_pages(html, page_map):
    for tag, page in page_map.items():
        pattern = rf'(<a href="#{tag}"[^>]*>.*?<span class="toc-dots"></span><span>)\d+(</span></a>)'
        html = re.sub(pattern, rf"\g<1>{page}\g<2>", html)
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

def main():
    print("[1/4] Menuliskan naskah HTML standar A5 sesuai template.pdf...")
    html_content = generate_book_html()
    with open(HTML_OUTPUT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"      Tersimpan: {HTML_OUTPUT} ({len(html_content)} karakter)")

    print("[2/4] Kompilasi Pass-1: Google Chrome Headless PDF...")
    compile_chrome(HTML_OUTPUT, PDF_OUTPUT)
    pdf_size = os.path.getsize(PDF_OUTPUT)
    print(f"      Pass-1 Berhasil: {PDF_OUTPUT} ({pdf_size // 1024} KB)")

    print("[3/4] Deteksi Halaman Nyata & Sinkronisasi Daftar Isi (Pass-2)...")
    detected = detect_heading_pages(PDF_OUTPUT)
    print(f"      Terdeteksi {len(detected)} target navigasi bab & subbab.")
    
    updated_html = update_toc_pages(html_content, detected)
    with open(HTML_OUTPUT, "w", encoding="utf-8") as f:
        f.write(updated_html)

    print("      Mengompilasi Ulang PDF Pass-2 dengan Nomor Halaman 100% Presisi...")
    compile_chrome(HTML_OUTPUT, PDF_OUTPUT)
    final_size = os.path.getsize(PDF_OUTPUT)
    total_p = get_pdf_page_count(PDF_OUTPUT)
    print(f"      PDF Final Siap: {PDF_OUTPUT} ({final_size // 1024} KB, Total {total_p} Halaman A5)")

    print("[4/4] Memperbarui BUKU_PANDUAN_FLUTTER_FRONTEND.md...")
    b1_p = detected.get("bab1", 9)
    b2_p = detected.get("bab2", 20)
    b3_p = detected.get("bab3", 25)
    b4_p = detected.get("bab4", 29)
    b5_p = detected.get("bab5", 33)
    b6_p = detected.get("bab6", 37)
    b7_p = detected.get("bab7", 40)
    b8_p = detected.get("bab8", 44)
    b9_p = detected.get("bab9", 46)
    b10_p = detected.get("bab10", 48)

    md_content = f"""# FLUTTER FUNDAMENTAL UNTUK PEMULA
**Menguasai Seni Menata Layout & Frontend Mobile dari Nol**

![Sampul Buku](assets/images/book_cover.jpg)

---

## INFORMASI PENERBITAN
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
Puji syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa. Berkat rahmat-Nya, buku *Flutter Fundamental untuk Pemula: Menguasai Seni Menata Layout & Frontend Mobile dari Nol* ini dapat hadir di hadapan pembaca dan rekan-rekan mahasiswa.

Buku ini disusun dengan mengutamakan analogi visual dunia nyata dan infografis edukatif berkualitas tinggi sebelum menyelami baris kode. Setiap bab dirancang sistematis bagi mahasiswa teknik informatika dan peserta magang front-end mobile.

---

## DAFTAR ISI INTERAKTIF
- [KETENTUAN HAK CIPTA (Hal. 3)](#ketentuan-hak-cipta-halaman-3)
- [KATA PENGANTAR (Hal. 4)](#kata-pengantar-halaman-4)
- [DAFTAR ISI (Hal. 5-8)](#daftar-isi-interaktif)
- [BAB 1: Mengenal Flutter, Lingkungan Kerja, dan Program Pertama (Hal. {b1_p})](#bab-1-mengenal-flutter-lingkungan-kerja-dan-program-pertama)
- [BAB 2: Kerangka Rumah Aplikasi: Scaffold dan SafeArea (Hal. {b2_p})](#bab-2-kerangka-rumah-aplikasi-scaffold-dan-safearea)
- [BAB 3: Fondasi Layout 1 Dimensi: Keajaiban Row dan Column (Hal. {b3_p})](#bab-3-fondasi-layout-1-dimensi-keajaiban-row-dan-column)
- [BAB 4: Kotak Ajaib & Dunia Berlapis: Container dan Stack (Hal. {b4_p})](#bab-4-kotak-ajaib--dunia-berlapis-container-dan-stack)
- [BAB 5: Menjinakkan Konten Panjang: ListView dan GridView (Hal. {b5_p})](#bab-5-menjinakkan-konten-panjang-listview-dan-gridview)
- [BAB 6: Jiwa dari Desain: Tipografi, Warna, dan Gambar (Hal. {b6_p})](#bab-6-jiwa-dari-desain-tipografi-warna-dan-gambar)
- [BAB 7: Menghidupkan Layar: StatefulWidget dan Gestur (Hal. {b7_p})](#bab-7-menghidupkan-layar-statefulwidget-dan-gestur)
- [BAB 8: Pintu Gerbang Informasi: Formulir & Validasi Elegan (Hal. {b8_p})](#bab-8-pintu-gerbang-informasi-formulir--validasi-elegan)
- [BAB 9: Satu Kode Semua Layar: Layout Responsif & Adaptif (Hal. {b9_p})](#bab-9-satu-kode-semua-layar-layout-responsif--adaptif)
- [BAB 10: Karya Akhir: Animasi Mikro & Proyek Capstone (Hal. {b10_p})](#bab-10-karya-akhir-animasi-mikro--proyek-capstone)

---

## BAB 1: Mengenal Flutter, Lingkungan Kerja, dan Program Pertama

![Mental Model Flutter](assets/images/bab1_mental_model.jpg)

*GAMBAR : Mental model Flutter: Konsep balok Lego Widget Tree dan pelukis digital Impeller yang melukis 120 FPS langsung di atas kanvas.*

![Alur Setup Flutter](assets/images/bab0_setup_flow.jpg)

*GAMBAR : Diagram alur proses instalasi dan konfigurasi lingkungan kerja Flutter SDK pada Linux dan Windows hingga siap diuji coba di ponsel.*

---

## BAB 2: Kerangka Rumah Aplikasi: Scaffold dan SafeArea

![Cetak Biru Scaffold](assets/images/bab2_scaffold_blueprint.jpg)

*GAMBAR : Cetak biru arsitektur Scaffold: AppBar sebagai atap, Body sebagai ruang utama, FAB sebagai aksi utama, dan SafeArea pelindung notch.*

---

## BAB 3: Fondasi Layout 1 Dimensi: Keajaiban Row dan Column

![Tata Letak Row dan Column](assets/images/bab3_row_column.jpg)

*GAMBAR : Tata letak 1 dimensi: Komparasi sumbu utama Row (horizontal) vs Column (vertikal) serta pencegahan garis belang overflow dengan Expanded.*

---

## BAB 4: Kotak Ajaib & Dunia Berlapis: Container dan Stack

![Container Box Model dan Stack](assets/images/bab4_container_stack.jpg)

*GAMBAR : Anatomi Box Model Container (Margin, Border, Padding, Konten) dan sistem tumpukan 3D sumbu Z dengan Stack & Positioned.*

---

## BAB 5: Menjinakkan Konten Panjang: ListView dan GridView

![Virtualisasi ListView](assets/images/bab5_listview_virtualization.jpg)

*GAMBAR : Efisiensi memori: Column statis yang membebani RAM vs virtualisasi ListView.builder yang memuat data secara cerdas saat bergulir.*

---

## BAB 6: Jiwa dari Desain: Tipografi, Warna, dan Gambar

![Sistem Desain Material 3](assets/images/bab6_design_system.jpg)

*GAMBAR : Tiga pilar visual desain: Skala hirarki tipografi, palet warna Material 3, serta penanganan gambar jaringan dengan error fallback.*

---

## BAB 7: Menghidupkan Layar: StatefulWidget dan Gestur

![Interaktivitas StatefulWidget](assets/images/bab7_stateful_lifecycle.jpg)

*GAMBAR : Perbandingan perilaku StatelessWidget yang statis seperti patung lilin vs reaktivitas dinamis StatefulWidget melalui setState().*

---

## BAB 8: Pintu Gerbang Informasi: Formulir & Validasi Elegan

![Formulir dan Validasi](assets/images/bab8_form_validation.jpg)

*GAMBAR : Anatomi formulir digital yang ramah: Resepsionis verifikasi paspor, controller input, dan indikator validasi real-time.*

---

## BAB 9: Satu Kode Semua Layar: Layout Responsif & Adaptif

![Layout Responsif](assets/images/bab9_responsive_layout.jpg)

*GAMBAR : Filosofi air Bruce Lee dalam desain responsif: Tampilan 1 kolom ponsel cerdas yang mengembang luwes menjadi 2 kolom di tablet.*

---

## BAB 10: Karya Akhir: Animasi Mikro & Proyek Capstone

![Animasi Mikro dan Hero](assets/images/bab10_micro_animations.jpg)

*GAMBAR : Bumbu rahasia animasi mikro dan efek gambar terbang Hero widget melintasi dua layar tanpa rumus matematika rumit.*
"""
    with open(MD_OUTPUT, "w", encoding="utf-8") as f:
        f.write(md_content)

    print("Selesai! Seluruh proses penyesuaian tata letak template.pdf dan sinkronisasi halaman telah rampung.")

if __name__ == "__main__":
    main()
