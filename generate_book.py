#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script Generator Buku Panduan Flutter Front-End & PDF Compiler
Disusun untuk menghasilkan Markdown berstandar penerbitan komersial
dan mengonversinya menjadi PDF berkualitas cetak tinggi melalui Google Chrome Headless.
"""

import os
import subprocess

def get_book_markdown():
    return """<style>
  /* CSS Styling untuk Render Buku & PDF Berkualitas Percetakan */
  @page {
    size: A4;
    margin: 20mm 15mm 20mm 15mm;
    @bottom-right {
      content: counter(page);
      font-size: 9pt;
      color: #64748B;
    }
  }
  @media print {
    .page-break { page-break-after: always; }
    h1 { page-break-before: always; }
    h1.no-break { page-break-before: avoid; }
    pre { page-break-inside: avoid; }
    table { page-break-inside: avoid; }
    .cover-page { page-break-after: always; }
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    line-height: 1.7;
    color: #1E293B;
    font-size: 10.5pt;
  }
  /* COVER PAGE STYLING */
  .cover-container {
    height: 94vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 40px 30px;
    background: linear-gradient(145deg, #02569B 0%, #012A4A 60%, #001220 100%);
    color: #FFFFFF;
    border-radius: 12px;
    box-sizing: border-box;
    page-break-after: always;
  }
  .cover-top {
    border-bottom: 2px solid rgba(255, 255, 255, 0.2);
    padding-bottom: 20px;
  }
  .cover-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.15);
    border: 1px solid rgba(255, 255, 255, 0.3);
    color: #64B5F6;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 9pt;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
  }
  .cover-middle {
    margin: 40px 0;
  }
  .cover-title {
    font-size: 32pt;
    font-weight: 900;
    line-height: 1.15;
    color: #FFFFFF;
    margin: 15px 0;
    letter-spacing: -0.5px;
  }
  .cover-subtitle {
    font-size: 14pt;
    font-weight: 400;
    color: #90CAF9;
    line-height: 1.5;
    margin-bottom: 25px;
  }
  .cover-art {
    margin: 25px 0;
    padding: 20px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px dashed rgba(255, 255, 255, 0.2);
    border-radius: 12px;
    font-family: monospace;
    font-size: 9pt;
    color: #81D4FA;
    white-space: pre;
    line-height: 1.25;
    text-align: center;
  }
  .cover-tags {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 15px;
  }
  .cover-tag-item {
    background: rgba(2, 136, 209, 0.3);
    border: 1px solid rgba(129, 212, 250, 0.3);
    color: #E1F5FE;
    font-size: 8pt;
    padding: 4px 10px;
    border-radius: 6px;
  }
  .cover-bottom {
    border-top: 1px solid rgba(255, 255, 255, 0.2);
    padding-top: 20px;
    display: flex;
    justify-content: space-between;
    font-size: 9.5pt;
    color: #B0BEC5;
  }
  .cover-author strong {
    color: #FFFFFF;
  }
  /* CAPTION STYLING */
  .image-caption {
    font-size: 9pt;
    color: #475569;
    background: #F1F5F9;
    border-left: 3px solid #02569B;
    padding: 8px 14px;
    margin-top: -8px;
    margin-bottom: 22px;
    border-radius: 0 6px 6px 0;
    font-style: italic;
  }
  .image-caption strong {
    font-style: normal;
    color: #0F172A;
  }
  blockquote {
    border-left: 4px solid #02569B;
    background: #F0F7FC;
    padding: 12px 18px;
    border-radius: 0 8px 8px 0;
    margin: 18px 0;
  }
  pre {
    background: #0F172A;
    color: #F8FAFC;
    padding: 16px;
    border-radius: 10px;
    font-size: 9pt;
    overflow-x: auto;
    border: 1px solid #1E293B;
  }
  code {
    font-family: 'Consolas', 'Courier New', Courier, monospace;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
  }
  table, th, td {
    border: 1px solid #CBD5E1;
  }
  th {
    background-color: #F1F5F9;
    padding: 10px;
    text-align: left;
    font-weight: 700;
  }
  td {
    padding: 8px 10px;
  }
</style>

<div class="cover-container">
  <div class="cover-top">
    <div class="cover-badge">OFFICIAL INTERNSHIP & DEVELOPER HANDBOOK</div>
    <div style="font-size: 8.5pt; color: #90CAF9; margin-top: 6px;">STANDAR INDUSTRI REKAYASA PERANGKAT LUNAK MOBILE</div>
  </div>

  <div class="cover-middle">
    <div class="cover-title">SENI MENATA LAYOUT FLUTTER</div>
    <div class="cover-subtitle">Panduan Komprehensif Front-End Mobile: Dari Nol Hingga Standar Industri Silicon Valley</div>

    <div class="cover-art">
   +-------------------------------------------------------------+
   |  [FLUTTER FRONT-END GUILD: VISUAL LAYOUT MASTERCLASS]       |
   |                                                             |
   |     AppContainer (Root)                                     |
   |      └── Scaffold (Pondasi Layar)                           |
   |           ├── AppBar [ Header & Sapaan Pengguna ]           |
   |           ├── Body   [ Multi-Device Adaptive Layout ]       |
   |           │    ├── ListView (Virtualisasi 10.000 Item)      |
   |           │    └── Stack [ Hero Animation 60-120 FPS ]      |
   |           └── BottomNav [ Navigasi Presisi Jari ]           |
   |                                                             |
   |  "Everything is a Widget, Master the Tree, Build Future"    |
   +-------------------------------------------------------------+
    </div>

    <div class="cover-tags">
      <span class="cover-tag-item">Visual First: Analogi Gambar</span>
      <span class="cover-tag-item">Setup Lengkap Linux & Windows</span>
      <span class="cover-tag-item">Material Design 3</span>
      <span class="cover-tag-item">Zero Pixel Overflow Guarantee</span>
      <span class="cover-tag-item">Full Capstone Project: BiteGo</span>
    </div>
  </div>

  <div class="cover-bottom">
    <div class="cover-author">
      <strong>Penulis:</strong> Lead Software Engineer & Front-End Guild Master<br>
      <strong>Divisi:</strong> Mobile Engineering Department – Front-End Guild
    </div>
    <div style="text-align: right;">
      <strong>Edisi:</strong> 1.0 (Commercial Edition)<br>
      <strong>Framework:</strong> Flutter 3.x+ (Dart 3 Ready)
    </div>
  </div>
</div>

<div class="page-break"></div>

---

# KATA PENGANTAR DARI LEAD ENGINEER

*Halo anak magang, selamat datang di tim mobile engineering kami!*

Pertama-tama, tarik napas dalam-dalam dan rileks. Ketika hari pertama kamu masuk ke kantor dan melihat codebase aplikasi perusahaan dengan ratusan file, adalah hal yang sangat manusiawi jika kamu merasa kewalahan (*overwhelmed*). Banyak orang mengira bahwa seorang *Senior Software Engineer* di perusahaan teknologi dunia lahir dengan bakat magis yang bisa langsung mengetik kode tanpa berpikir. Kenyataan sesungguhnya? **Tidak sama sekali.**

Kami semua pernah berada di posisimu: duduk di depan monitor yang menyala, menatap layar putih kosong, dan bingung harus menaruh widget apa terlebih dahulu.

Kabar baiknya, kamu sudah memiliki modal yang sangat berharga: **kamu sudah paham dasar logika pemrograman Dart.** Kamu sudah mengerti bagaimana `if/else` memilih jalan, bagaimana `for` berulang, dan bagaimana fungsi memproses data. Sekarang, tugas kita bersama adalah memindahkan logika tersebut ke atas kanvas visual yang indah.

### Kenapa Buku Ini Ditulis Berbeda?

Sebagian besar buku teks pemrograman di pasaran memiliki penyakit yang sama: mereka langsung menghujani pemula dengan ratusan istilah abstrak, kode yang rumit tanpa konteks, dan definisi kaku ala kamus ensiklopedia. Akibatnya, banyak pemula merasa bahwa membuat tampilan aplikasi itu rumit dan membosankan.

Di buku ini, saya sebagai mentormu menggunakan filosofi:
1. **Visual Terlebih Dahulu (*Picture First*)**: Setiap kali kita masuk ke konsep baru, kamu akan melihat gambaran sketsa atau diagram visual terlebih dahulu. Di bawah setiap gambar, disertakan caption penjelas standar buku formal.
2. **Setup Lengkap Linux & Windows**: Kami menyertakan bab khusus (Bab 0) yang memandu langkah demi langkah instalasi Flutter SDK, Android Studio, VS Code, konfigurasi PATH, hingga aplikasi perdanamu berjalan mulus di laptopmu.
3. **Kisah & Analogi Nyata**: Kita akan berbicara tentang balok Lego, lemari pakaian, etalase kue, resepsionis hotel, dan kanvas lukis.
4. **Konsep & Definisi Mengalir Santai**: Definisi mengalir secara alami saat kamu membutuhkannya, tidak menghafal kaku.
5. **Hands-on Lab dengan Tampilan Nyata**: Setiap akhir bab berisi tantangan membuat komponen tampilan nyata yang biasa kamu temukan di aplikasi populer (Instagram, Gojek, Airbnb, Spotify) lengkap dengan kode utuh yang siap dicoba.

Ingat pesan saya: **Dalam rekayasa front-end, kesalahan dan tampilan yang berantakan bukanlah aib, melainkan batu loncatan.** Jika layarmu memunculkan garis belang-belang kuning-hitam (*overflow*), tersenyumlah! Itu adalah cara Flutter berbisik padamu untuk mengatur ruang dengan lebih baik.

Selamat membaca, bereksperimen, dan selamat merakit aplikasi impianmu!

*Warm regards,*  
**Lead Software Engineer & Mentormu**

<div class="page-break"></div>

---

# DAFTAR ISI LENGKAP

- [KATA PENGANTAR DARI LEAD ENGINEER](#kata-pengantar-dari-lead-engineer)
- [PETA JALAN PEMBELAJARAN (VISUAL ROADMAP)](#peta-jalan-pembelajaran-visual-roadmap)
- [BAB 0: PERSIAPAN TEMPUR – PANDUAN LENGKAP INSTALASI FLUTTER DI LINUX & WINDOWS](#bab-0-persiapan-tempur--panduan-lengkap-instalasi-flutter-di-linux--windows)
  - 0.1 Sketsa Visual: Alur Instalasi dan Konfigurasi Lingkungan Kerja
  - 0.2 Spesifikasi Komputer yang Direkomendasikan
  - 0.3 Panduan Instalasi di Sistem Operasi Linux (Ubuntu/Debian, Fedora, Arch)
  - 0.4 Panduan Instalasi di Sistem Operasi Microsoft Windows (10/11)
  - 0.5 Konfigurasi Editor Utama: Visual Studio Code & Ekstensi Resmi
  - 0.6 Menyiapkan Mesin Pengujian: Emulator Android vs HP Fisik (USB Debugging)
  - 0.7 Mendiagnosis Kesehatan Sistem dengan `flutter doctor`
  - 0.8 Menjalankan Aplikasi Pertama: Perintah Sakral `flutter create` & `flutter run`
  - 0.9 Kotak Obat P3K (Troubleshooting Masalah Instalasi Umum)
- [BAB 1: MENTAL MODEL FLUTTER – MENATAP KANVAS DIGITAL](#bab-1-mental-model-flutter--menatap-kanvas-digital)
  - 1.1 Sketsa Visual: Pelukis Digital & Balok Lego
  - 1.2 Cerita Analogi: Mengapa Flutter Berbeda?
  - 1.3 Penjelasan Inti: Apa itu "Widget Tree"?
  - 1.4 Anatomi Kode Pertama Kita
  - 1.5 Misi Magang 1: Merakit Kartu Identitas Magang (Intern ID Badge)
- [BAB 2: KERANGKA RUMAH APLIKASI – SCAFFOLD & SAFEAREA](#bab-2-kerangka-rumah-aplikasi--scaffold--safearea)
  - 2.1 Sketsa Visual: Cetak Biru Gedung Bertingkat
  - 2.2 Cerita Analogi: Menjinakkan Poni HP (Notch & Dynamic Island)
  - 2.3 Mengenal Komponen Penjaga Tampilan
  - 2.4 Properti Kunci Scaffold
  - 2.5 Misi Magang 2: Merancang Halaman Depan "Artisan Coffee House"
- [BAB 3: FONDASI LAYOUT 1 DIMENSI – KEAJAIBAN ROW & COLUMN](#bab-3-fondasi-layout-1-dimensi--keajaiban-row--column)
  - 3.1 Sketsa Visual: Rak Buku Vertikal vs Gantungan Baju Horizontal
  - 3.2 Analogi & Navigasi: Menemukan Arah dengan Dua Sumbu (Axis)
  - 3.3 Mengapa Layar Meledak? Penyakit Garis Belang Kuning-Hitam
  - 3.4 Pasukan Penyelamat: Expanded, Flexible, dan Spacer
  - 3.5 Misi Magang 3: Membangun Kartu Statistik Profil Pengguna
- [BAB 4: KOTAK AJAIB & DUNIA BERLAPIS – CONTAINER & STACK](#bab-4-kotak-ajaib--dunia-berlapis--container--stack)
  - 4.1 Sketsa Visual: Kotak Kado Berlapis & Stiker di Atas Jaket
  - 4.2 Analogi & Filosofi: Wadah Serbaguna Container
  - 4.3 Dekorasi Elegan: BoxDecoration, Radius, Shadow, dan Gradien
  - 4.4 Stack & Positioned: Menaruh Elemen di Ruang 3 Dimensi
  - 4.5 Misi Magang 4: Merancang Kartu Kredit Digital Neumorphic / Glassmorphism
- [BAB 5: MENJINAKKAN KONTEN PANJANG – LISTVIEW & GRIDVIEW](#bab-5-menjinakkan-konten-panjang--listview--gridview)
  - 5.1 Sketsa Visual: Gulungan Papirus vs Ban Berjalan Pabrik Cerdas
  - 5.2 Analogi: Mengapa Column Biasa Menyerah pada Konten Panjang?
  - 5.3 Rahasia ListView.builder: Konsep Lazy Loading / Virtualisasi
  - 5.4 GridView: Menata Etalase Produk E-Commerce
  - 5.5 Misi Magang 5: Merakit Halaman Menu Restoran & Katalog Makanan
- [BAB 6: JIWA DARI DESAIN – TIPOGRAFI, WARNA, & GAMBAR](#bab-6-jiwa-dari-desain--tipografi-warna--gambar)
  - 6.1 Sketsa Visual: Butik Busana & Palet Warna Seniman
  - 6.2 Tipografi yang Berbicara: Hirarki Teks & Google Fonts
  - 6.3 Menangani Gambar Nyata: Image.network, Placeholder, & Error Handling
  - 6.4 Misi Magang 6: Merancang Banner Majalah Tren Teknologi (Editorial Card)
- [BAB 7: MENGHIDUPKAN LAYAR – STATEFULWIDGET & GESTURES](#bab-7-menghidupkan-layar--statefulwidget--gestures)
  - 7.1 Sketsa Visual: Patung Lilin Museum vs Robot Cerdas Interaktif
  - 7.2 Analogi: Saklar Lampu, Papan Skor, dan Ritual Sakral setState()
  - 7.3 Merasakan Sentuhan: InkWell vs GestureDetector
  - 7.4 Misi Magang 7: Membuat Tombol Like Animatif & Penghitung Belanja Interaktif
- [BAB 8: PINTU GERBANG INFORMASI – FORMULIR & VALIDASI ELEGAN](#bab-8-pintu-gerbang-informasi--formulir--validasi-elegan)
  - 8.1 Sketsa Visual: Petugas Resepsionis Hotel Bintang Lima
  - 8.2 Mengontrol Teks: TextEditingController & FocusNode
  - 8.3 Dekorasi Input yang Memanjakan Mata (InputDecoration)
  - 8.4 Misi Magang 8: Halaman Masuk & Pendaftaran Akun Modern
- [BAB 9: SATU KODE SEMUA LAYAR – LAYOUT RESPONSIF & ADAPTIF](#bab-9-satu-kode-semua-layar--layout-responsif--adaptif)
  - 9.1 Sketsa Visual: Filosofi Air Bruce Lee Menemui Segala Wadah
  - 9.2 Mengukur Layar dengan MediaQuery vs Membatasi dengan LayoutBuilder
  - 9.3 Mengatasi Baris Berdesakan dengan Widget Wrap
  - 9.4 Misi Magang 9: Dashboard Analitik Multi-Perangkat (HP & Tablet)
- [BAB 10: KARYA AKHIR – ANIMASI MIKRO & PROYEK CAPSTONE](#bab-10-karya-akhir--animasi-mikro--proyek-capstone)
  - 10.1 Sketsa Visual: Bumbu Rahasia Chef & Ilusi Pesulap
  - 10.2 Animasi Mulus Tanpa Pusing: AnimatedContainer & Hero Widget
  - 10.3 Capstone Project: Membangun Aplikasi "BiteGo Gourmet Delivery"
  - 10.4 Panduan Mengonversi Dokumen Ini Menjadi File PDF Siap Cetak
- [EPILOG: PESAN TERAKHIR DARI LEAD ENGINEER](#epilog-pesan-terakhir-dari-lead-engineer)

<div class="page-break"></div>

---

# PETA JALAN PEMBELAJARAN (VISUAL ROADMAP)

Perjalanan belajarmu dirancang seperti mendaki gunung bertingkat. Jangan melompat ke puncak sebelum menjejakkan kaki di pos-pos penting berikut:

```
                  [PUNCAK: LEVEL INDUSTRI]
                             ▲
                             │
            ┌────────────────┴────────────────┐
            │   BAB 10: Animasi & Capstone    │ ◄── Siap Rilis ke Production!
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 9: Responsif & Multi-Device │ ◄── Tampil Indah di Semua HP
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │  BAB 8: Form Input & Validasi   │ ◄── Menerima Data Pengguna
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │  BAB 7: Interaktivitas & State  │ ◄── Layar Menjadi Hidup & Dinamis
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 6: Tipografi & Visual Asset │ ◄── Tampilan Menawan & Berkarakter
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 5: Konten Bergulir (List)   │ ◄── Mengelola Ratusan Data
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 4: Kotak & Lapisan (Stack)  │ ◄── Kedalaman 3D & Dekorasi Mewah
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 3: Tata Letak 1D (Row/Col)  │ ◄── Menguasai Grid Sumbu X & Y
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │  BAB 2: Rangka Rumah (Scaffold) │ ◄── Menjinakkan Notch & Struktur
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 1: Mental Model & Balok Lego│ ◄── "Everything is a Widget!"
            └────────────────┬────────────────┘
                             ▲
            ┌────────────────┴────────────────┐
            │ BAB 0: Setup Linux & Windows    │ ◄── Pondasi Instalasi Mesin Tempur
            └─────────────────────────────────┘
```
<div class="image-caption"><strong>Gambar 0.1:</strong> Peta Jalan Kurikulum Pembelajaran Front-End Mobile Flutter Dari Nol Hingga Tingkat Industri (8-Week Sprint Pathway).</div>

> [!NOTE]
> **Komitmen Waktu Belajar**: Luangkan waktu 1 hingga 2 jam per bab. Jangan hanya membaca teksnya, ketik kodenya sendiri di laptopmu. Otot jemarimu perlu mengingat pola pengetikan kurung kurawal dan koma di Flutter!

<div class="page-break"></div>

---

# BAB 0: PERSIAPAN TEMPUR – PANDUAN LENGKAP INSTALASI FLUTTER DI LINUX & WINDOWS

## 0.1 Sketsa Visual: Alur Instalasi dan Konfigurasi Lingkungan Kerja

Sebelum seorang prajurit berangkat ke medan pertempuran, ia harus mengasah pedang dan memastikan baju zirahnya terpasang sempurna. Di dunia programming, lingkungan pengembangan (*development environment*) adalah senjata utamamu:

```
 +-----------------------------------------------------------------------------------+
 |                    ALUR LENGKAP INSTALASI & PERSIAPAN TEMPUR                      |
 |                                                                                   |
 |  [LANGKAH 1] Unduh Flutter SDK Resmi ──► [LANGKAH 2] Ekstrak ke Direktori Bersih  |
 |                                                                  │                |
 |                                                                  ▼                |
 |  [LANGKAH 4] Pasang Android Studio   ◄── [LANGKAH 3] Daftarkan PATH ke Sistem OS  |
 |  (Android SDK & Build Tools)                                                      |
 |             │                                                                     |
 |             ▼                                                                     |
 |  [LANGKAH 5] Terima Lisensi Resmi: flutter doctor --android-licenses              |
 |             │                                                                     |
 |             ▼                                                                     |
 |  [LANGKAH 6] Pasang VS Code + Ekstensi Flutter & Dart                             |
 |             │                                                                     |
 |             ▼                                                                     |
 |  [LANGKAH 7] Jalankan Diagnosis: flutter doctor -v (Semua Hijau [v])              |
 |             │                                                                     |
 |             ▼                                                                     |
 |  [LANGKAH 8] Jalankan Aplikasi: flutter create halo_app && flutter run            |
 +-----------------------------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 0.2:</strong> Diagram Alur Proses Instalasi, Konfigurasi Path, dan Pengujian Lingkungan Kerja Flutter SDK pada Komputer.</div>

---

## 0.2 Spesifikasi Komputer yang Direkomendasikan

Sebelum mengunduh berkas, pastikan spesifikasi komputermu memenuhi standar minimum agar proses *compiling* tidak membuat laptopmu panas berlebihan:

| Komponen | Spesifikasi Minimum | Rekomendasi Standar Industri |
| :--- | :--- | :--- |
| **Sistem Operasi** | Linux 64-bit (Ubuntu 20.04+) / Windows 10 64-bit | Ubuntu 22.04/24.04 LTS / Windows 11 64-bit |
| **Prosesor (CPU)** | Intel Core i3 / AMD Ryzen 3 (4 Cores) | Intel Core i5/i7 gen 11+ / AMD Ryzen 5/7 |
| **RAM** | 8 GB | 16 GB atau lebih (Penting saat menjalankan emulator) |
| **Penyimpanan (Disk)** | 10 GB ruang kosong (SSD sangat disarankan) | 25 GB+ ruang kosong pada SSD NVMe |
| **Koneksi Internet** | 10 Mbps (Untuk download SDK & dependensi) | Koneksi stabil tanpa limit kuota ketat |

---

## 0.3 Panduan Instalasi di Sistem Operasi Linux (Ubuntu/Debian, Fedora, Arch)

Bagi kamu pengguna Linux, sistem operasimu adalah pilihan favorit para engineer kelas dunia karena kinerjanya yang sangat ringan dan ramah terhadap penggunaan RAM.

### Langkah 1: Pasang Perkakas Dependensi Inti
Buka Terminal (`Ctrl + Alt + T`), lalu jalankan perintah berikut sesuai distro Linux-mu:

**Untuk Ubuntu / Debian / Linux Mint:**
```bash
sudo apt update
sudo apt install -y curl git unzip xz-utils zip libglu1-mesa \
  clang cmake ninja-build pkg-config libgtk-3-dev
```

**Untuk Fedora:**
```bash
sudo dnf install -y curl git unzip xz zip mesa-libGLU \
  clang cmake ninja-build pkgconf-pkg-config gtk3-devel
```

**Untuk Arch Linux / Manjaro:**
```bash
sudo pacman -Syu --needed base-devel git curl unzip xz zip glu \
  clang cmake ninja pkgconf gtk3
```

### Langkah 2: Unduh dan Ekstrak Flutter SDK
Sangat disarankan menaruh SDK di dalam folder `development` pada Home direktori pribadimu:

```bash
# Buat folder khusus development
mkdir -p ~/development
cd ~/development

# Kloning repositori resmi cabang stabil (stable branch)
git clone https://github.com/flutter/flutter.git -b stable
```

### Langkah 3: Mendaftarkan Path Flutter Secara Permanen
Agar perintah `flutter` dapat dipanggil dari folder mana saja di terminal:

1. Buka berkas konfigurasi shell dengan editor teks nano:
   ```bash
   nano ~/.bashrc
   ```
   *(Catatan: Jika kamu memakai zsh, ganti menjadi `nano ~/.zshrc`)*

2. Geser kursor ke baris paling bawah, lalu tambahkan baris berikut:
   ```bash
   export PATH="$PATH:$HOME/development/flutter/bin"
   ```

3. Simpan dengan menekan `Ctrl + O`, lalu `Enter`, dan keluar dengan `Ctrl + X`.
4. Muat ulang konfigurasi tanpa perlu restart komputer:
   ```bash
   source ~/.bashrc
   ```

5. Uji apakah path sudah aktif:
   ```bash
   which flutter
   flutter --version
   ```

### Langkah 4: Pasang Android Studio & Android SDK di Linux
1. Unduh **Android Studio** dari situs resmi: `https://developer.android.com/studio`.
2. Ekstrak arsip tarball:
   ```bash
   sudo tar -xvzf android-studio-*-linux.tar.gz -C /opt/
   /opt/android-studio/bin/studio.sh
   ```
3. Di dalam Android Studio Setup Wizard:
   - Pilih tipe instalasi **Standard**.
   - Masuk ke menu **Tools ──► SDK Manager**.
   - Masuk ke tab **SDK Tools**, centang opsi:
     - **Android SDK Command-line Tools (latest)** *(Wajib!)*
     - **Android SDK Platform-Tools**
     - **Android SDK Build-Tools**
   - Klik **Apply** dan tunggu proses pengunduhan selesai.

### Langkah 5: Setujui Lisensi Android
Buka kembali terminal dan jalankan:
```bash
flutter doctor --android-licenses
```
Tekan tombol `y` lalu `Enter` untuk setiap pertanyaan lisensi yang muncul di layar hingga selesai.

---

## 0.4 Panduan Instalasi di Sistem Operasi Microsoft Windows (10/11)

Bagi kamu pengguna Windows, ikuti langkah presisi berikut agar tidak terjebak masalah izin sistem:

### Langkah 1: Unduh Bundle Flutter SDK
1. Kunjungi portal resmi Flutter: `https://docs.flutter.dev/get-started/install/windows`.
2. Unduh berkas arsip zip: `flutter_windows_x.x.x-stable.zip`.
3. Buat folder baru di drive C komputermu bernama `src`:  
   `C:\src`
4. Ekstrak isi file zip ke dalam folder tersebut, sehingga strukturnya menjadi:  
   `C:\src\flutter`

> [!CAUTION]
> **Peringatan Keras**:  
> **JANGAN PERNAH** mengekstrak Flutter ke dalam folder `C:\Program Files\` atau folder yang memiliki spasi dan membutuhkan hak akses administrator istimewa! Hal ini akan menyebabkan script build Flutter gagal berjalan.

### Langkah 2: Mengatur Variabel Lingkungan (Environment Variables)
1. Pada bilah pencarian Windows di taskbar (*Search bar*), ketik: **"env"**.
2. Pilih menu: **"Edit the system environment variables"** (Edit variabel lingkungan sistem).
3. Klik tombol **"Environment Variables..."** di bagian kanan bawah.
4. Pada bagian **"User variables for [Nama Pengguna]"**, cari baris bernama **Path**, lalu klik tombol **Edit...**.
5. Klik tombol **New**, lalu ketikkan:  
   `C:\src\flutter\bin`
6. Klik **OK** pada semua jendela yang terbuka.
7. Buka jendela **PowerShell** atau **Command Prompt baru** (wajib jendela baru agar path termuat!), lalu ketik:
   ```powershell
   flutter --version
   ```

### Langkah 3: Pasang Android Studio & Konfigurasi SDK
1. Unduh penginstal `.exe` Android Studio dari situs resmi.
2. Jalankan penginstal dan ikuti wizard hingga selesai.
3. Buka Android Studio, masuk ke menu **More Actions** (atau **Tools**) ──► **SDK Manager**.
4. Di tab **SDK Tools**, pastikan mencentang:
   - **Android SDK Command-line Tools (latest)**
   - **Android SDK Platform-Tools**
5. Klik **Apply** dan tunggu hingga instalasi selesai.

### Langkah 4: Setujui Lisensi Android di Windows
Buka PowerShell, lalu ketik perintah:
```powershell
flutter doctor --android-licenses
```
Ketik `y` dan tekan `Enter` untuk seluruh lisensi yang ditanyakan.

---

## 0.5 Konfigurasi Editor Utama: Visual Studio Code

Visual Studio Code adalah editor paling ringan, cepat, dan populer untuk Flutter:

1. Unduh dan pasang **VS Code** dari `https://code.visualstudio.com/`.
2. Buka menu Extensions (`Ctrl + Shift + X`).
3. Cari ekstensi bernama **"Flutter"** (dibuat oleh *Dart Code*). Klik **Install**.
   *(Ekstensi bahasa **Dart** akan otomatis terpasang bersamanya)*.
4. **Bumbu Rahasia Produktivitas**:
   - Tekan `Ctrl + ,` untuk membuka Settings.
   - Ketik di bilah pencarian: `format on save`.
   - Centang opsi **Editor: Format On Save**. Sekarang setiap kali kamu menekan `Ctrl + S`, kode Flutter-mu akan otomatis dirapikan posisinya secara profesional!

---

## 0.6 Menyiapkan Mesin Pengujian: Emulator vs HP Fisik

Kamu memiliki dua pilihan untuk melihat tampilan antarmuka aplikasimu:

### Opsi A: Emulator Android (Virtual Device)
- **Kelebihan**: Tampilan ponsel langsung muncul di layar laptop bersebelahan dengan kodinganmu.
- **Kekurangan**: Memakan memori RAM sekitar 2–4 GB.
- **Cara Membuat**:
  1. Buka Android Studio ──► menu **Virtual Device Manager** (Device Manager).
  2. Klik **Create Device**, pilih tipe ponsel (contoh: *Pixel 7* atau *Pixel 8*).
  3. Pilih Release System Image terbaru (misal: Android 14 / UpsideDownCake).
  4. Klik **Finish**, lalu tekan ikon tombol play segitiga hijau untuk menyalakan emulator.

### Opsi B: Ponsel Fisik Android Asli (Sangat Direkomendasikan untuk Laptop Ringan!)
- **Kelebihan**: RAM laptop tidak terkuras, pengujian terasa 100% nyata di bawah jemarimu, frame rate mulus 120 FPS.
- **Cara Menghubungkan**:
  1. Di HP Android-mu, buka **Pengaturan** (Settings) ──► **Tentang Ponsel** (About Phone).
  2. Cari tulisan **Nomor Bentukan (Build Number)**, lalu ketuk sebanyak **7 kali berturut-turut** sampai muncul tulisan *"Anda kini adalah seorang pengembang!"*.
  3. Kembali ke Pengaturan utama ──► cari menu **Opsi Pengembang (Developer Options)**.
  4. Aktifkan saklar **USB Debugging** (Debugging USB).
  5. Hubungkan HP ke laptop dengan kabel data USB. Jika muncul jendela pop-up di layar HP *"Izinkan USB Debugging dari komputer ini?"*, centang dan klik **Izinkan (Allow)**.
  6. Periksa di terminal: `flutter devices`. Nama ponselmu akan langsung muncul di daftar!

---

## 0.7 Mendiagnosis Kesehatan Sistem dengan `flutter doctor`

Sekarang saatnya momen pembuktian! Jalankan perintah diagnosis dokter:

```bash
flutter doctor -v
```

Hasil diagnosis yang sempurna akan menampilkan semua tanda centang hijau:

```text
[✓] Flutter (Channel stable, 3.29.0, on Linux / Windows)
[✓] Android toolchain - develop for Android devices (Android SDK version 34.0.0)
[✓] Chrome - develop for the web
[✓] Android Studio (version 2024.1)
[✓] VS Code (version 1.96.0)
[✓] Connected device (1 available)
[✓] Network resources

• No issues found!
```

Jika muncul tanda centang hijau `[✓]` pada Flutter, Android toolchain, VS Code, dan Connected device, selamat! Laptopmu sudah resmi menjadi mesin tempur Mobile Front-End Engineer kelas dunia!

---

## 0.8 Menjalankan Aplikasi Pertama: Perintah Sakral `flutter create` & `flutter run`

Mari kita ciptakan aplikasi pertamamu sekarang juga:

### Langkah 1: Buat Proyek Baru
Buka terminal di folder proyek pilihanmu, lalu ketik:
```bash
flutter create aplikasi_magang_pertamaku
```
Flutter akan secara otomatis menyusun seluruh struktur direktori proyek lengkap dengan konfigurasi Gradle Android dan Runner iOS.

### Langkah 2: Masuk ke Direktori Proyek
```bash
cd aplikasi_magang_pertamaku
```

### Langkah 3: Menjalankan Aplikasi
Nyalakan emulatormu atau hubungkan HP fisikmu, lalu ketik:
```bash
flutter run
```

Dalam waktu beberapa puluh detik, aplikasi bawaan Flutter akan terpasang di ponselmu!

### Kekuatan Super: Hot Reload!
Coba buka file `lib/main.dart` di VS Code. Ubah warna `primarySwatch: Colors.blue` menjadi `Colors.purple`, lalu tekan `Ctrl + S` di VS Code (atau tekan tombol huruf `r` di terminal tempat `flutter run` berjalan).

**BAM!** Dalam waktu kurang dari **0.5 detik**, warna di layar HP ponselmu seketika berubah ungu tanpa memuat ulang aplikasi dari awal dan tanpa kehilangan data yang sedang kamu ketik! Itulah kekuatan sakral **Hot Reload** yang membuat developer Flutter bisa bekerja 5 kali lebih cepat daripada developer teknologi lainnya!

---

## 0.9 Kotak Obat P3K (Troubleshooting Masalah Instalasi Umum)

Jika kamu mengalami kendala di tengah jalan, jangan panik. Berikut obat mujarab untuk penyakit yang sering dialami pemula:

- **Penyakit 1: `flutter: command not found` di Linux atau Windows.**  
  *Penyebab:* Path Flutter belum ditambahkan ke variabel lingkungan atau kamu belum membuka jendela terminal baru setelah menyimpan konfigurasi.  
  *Obat:* Tutup seluruh jendela terminal/VS Code, buka kembali, dan pastikan baris `export PATH` di `~/.bashrc` (Linux) atau `C:\src\flutter\bin` di System Path (Windows) sudah tepat tanpa salah ketik huruf.

- **Penyakit 2: `cmdline-tools component is missing` pada flutter doctor.**  
  *Penyebab:* Opsi Command-line Tools belum dicentang di Android Studio.  
  *Obat:* Buka Android Studio ──► SDK Manager ──► Tab SDK Tools ──► Centang **Android SDK Command-line Tools (latest)** ──► Klik Apply.

- **Penyakit 3: `Android license status unknown`.**  
  *Penyebab:* Lisensi SDK belum disetujui secara digital.  
  *Obat:* Jalankan `flutter doctor --android-licenses` di terminal dan ketik `y` untuk setiap klausul persetujuan.

- **Penyakit 4: HP fisik tidak terdeteksi di `flutter devices`.**  
  *Penyebab:* Kabel USB hanya berjenis kabel pengisi daya (*charge-only*) atau opsi USB Debugging belum diizinkan.  
  *Obat:* Pastikan memakai kabel data berkualitas, ubah mode koneksi USB di HP dari "Hanya Mengisi Daya" menjadi "Transfer Berkas (MTP)", dan pastikan pop-up USB Debugging sudah disetujui (*Always allow*).

<div class="page-break"></div>

---

# BAB 1: MENTAL MODEL FLUTTER – MENATAP KANVAS DIGITAL

## 1.1 Sketsa Visual: Pelukis Digital & Balok Lego

Sebelum kita mengetik satu baris kode pun, pejamkan mata sejenak dan perhatikan sketsa arsitektur visual di bawah ini:

```
        +-------------------------------------------------------+
        |                 LAYAR SMARTPHONE KAMU                 |
        |                                                       |
        |     +-------------------------------------------+     |
        |     |         WIDGET A (Kotak Pembungkus)       |     |
        |     |                                           |     |
        |     |   +-----------------------------------+   |     |
        |     |   |    WIDGET B (Baris Horizontal)    |   |     |
        |     |   |                                   |   |     |
        |     |   |  +-----------+     +-----------+  |   |     |
        |     |   |  | WIDGET C1 |     | WIDGET C2 |  |   |     |
        |     |   |  |  (Ikon)   |     |  (Teks)   |  |   |     |
        |     |   |  +-----------+     +-----------+  |   |     |
        |     |   +-----------------------------------+   |     |
        |     +-------------------------------------------+     |
        |                                                       |
        +-------------------------------------------------------+

             HIERARKI POHON KELUARGA (WIDGET TREE):
                            Widget A (Kakek)
                                   │
                                   ▼
                            Widget B (Ayah)
                             ┌─────┴─────┐
                             ▼           ▼
                      Widget C1       Widget C2
                       (Anak 1)        (Anak 2)
```
<div class="image-caption"><strong>Gambar 1.1:</strong> Mental Model Hubungan Balok Lego dan Pohon Widget Tree di Layar Ponsel Mobile.</div>

---

## 1.2 Cerita Analogi: Mengapa Flutter Berbeda?

Bayangkan kamu sedang bermain dengan set permainan **Balok Lego**. 

Di dunia nyata, jika kamu ingin membuat sebuah istana megah, kamu tidak mengukirnya dari sebongkah batu marmer besar yang utuh. Apa yang kamu lakukan? Kamu mengambil satu lempengan lantai dasar. Di atas lantai dasar, kamu pasang empat pilar balok merah. Di atas pilar, kamu tumpangkan balok atap segitiga biru. Di atas atap, kamu pasang miniatur bendera kecil berwarna emas.

Balok bendera berada di dalam balok atap. Balok atap bertengger di atas balok pilar. Balok pilar menancap kuat pada lantai dasar.

**Itulah persis cara kerja Flutter!**

Di banyak teknologi lain (seperti web tradisional era lama), antarmuka sering kali diperlakukan seperti dokumen koran: ada teks di sini, ada gaya CSS terpisah di sana, lalu ada kode JavaScript di tempat lain yang berusaha mencari elemen tersebut. 

Tetapi di Flutter, filosofi utamanya adalah:

> **"Everything is a Widget" (Segala Sesuatu adalah Widget)**

Tombol adalah widget. Teks adalah widget. Warna latar belakang adalah widget. Jarak kosong antar tulisan (*padding*) adalah widget. Bahkan aturan posisi agar suatu elemen berada di tengah layar (`Center`) juga adalah sebuah widget!

### Analogi Kedua: Si Pelukis Berkecepatan Tinggi (Skia & Impeller)

Tahukah kamu rahasia mengapa aplikasi Flutter terasa sangat mulus, licin, dan tidak patah-patah?

Bayangkan Flutter memiliki seorang **Pelukis Mahir** di dalam smartphone pengguna. Pelukis ini bernama *Impeller* (atau *Skia* pada versi terdahulu). Sistem operasi Android atau iOS hanya meminjamkan satu helai kain kanvas kosong seukuran layar handphone kepada Flutter. 

Setiap kali aplikasi berjalan, Flutter tidak meminta bantuan komponen tombol bawaan Android yang kaku atau tombol bawaan iOS yang berbeda gaya. Flutter mengambil kuasnya sendiri, lalu melukis setiap piksel warna, bayangan tombol, dan lekukan huruf dengan kecepatan **60 hingga 120 kali per detik** langsung di atas kanvas tersebut!

Inilah sebabnya tampilan aplikasi yang kamu buat di laptopmu akan terlihat **persis sama 100% identik** baik saat dijalankan di HP Samsung murah, Google Pixel, maupun iPhone seri tertinggi. Kamu memegang kendali penuh atas setiap titik piksel di layar.

---

## 1.3 Penjelasan Inti: Apa itu "Widget Tree"?

Sekarang mari kita turunkan pemahaman visual di atas ke dalam istilah teknis yang santai.

Ketika kita menyusun widget di dalam widget lain, kita sedang membentuk sebuah struktur bernama **Widget Tree (Pohon Widget)**. Walaupun dinamakan pohon, di dunia komputer pohon ini tumbuh **terbalik**: akarnya berada di atas (*root*), dan daun-daunnya menjalar ke bawah (*leaves*).

Setiap widget memiliki hubungan keluarga:
1. **Parent (Orang Tua / Pembungkus)**: Widget yang menampung widget lain di dalamnya. Contohnya sebuah kotak pembungkus.
2. **Child / Children (Anak)**: 
   - Jika suatu widget hanya bisa menampung **satu anak saja**, propertinya disebut `child`. Contoh: Widget `Center(child: Text('Halo'))`.
   - Jika suatu widget bisa menampung **banyak anak sekaligus**, propertinya disebut `children` (berbentuk daftar/array `[...]`). Contoh: Widget baris atau kolom yang punya banyak item.

---

## 1.4 Anatomi Kode Pertama Kita

Mari kita bedah sebuah kode pondasi aplikasi Flutter yang paling murni:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(
    const MaterialApp(
      home: Scaffold(
        body: Center(
          child: Text(
            'Halo Mentor, Saya Siap Belajar!',
            style: TextStyle(
              fontSize: 20,
              fontWeight: FontWeight.bold,
              color: Colors.blueAccent,
            ),
          ),
        ),
      ),
    ),
  );
}
```

### Bedah Anatomi Baris Demi Baris:
- `import 'package:flutter/material.dart';`  
  *Artinya:* Kita meminjam kotak perkakas resmi milik Google bernama "Material Design" yang berisi ribuan widget siap pakai (tombol, teks, warna, ikon modern).
- `void main() => runApp(...)`  
  *Artinya:* Gerbang utama tempat aplikasi pertama kali dinyalakan oleh sistem operasi smartphone. Perintah `runApp()` berkata: *"Hei Flutter, ambil kanvas ini dan bentangkan widget di bawah ini ke seluruh layar!"*
- `MaterialApp`  
  *Artinya:* Pembungkus paling luar yang mengatur tema warna global, sistem navigasi antar halaman, dan arah tulisan.
- `Scaffold`  
  *Artinya:* Rangka dasar putih bersih sebuah layar ponsel (nanti kita bedah tuntas di Bab 2).
- `Center`  
  *Artinya:* Widget penata posisi yang dengan setia menarik anaknya agar tepat berada di titik pusat gravitasi layar.
- `Text`  
  *Artinya:* Daun terujung pada ranting kita, yang bertugas menampilkan untaian huruf dengan gaya (*style*) ukuran 20 piksel, tebal (*bold*), dan berwarna biru cerah.

---

## 1.5 Misi Magang 1: Merakit Kartu Identitas Magang (Intern ID Badge)

### Target Tampilan yang Diinginkan:
Di hari pertamamu, manajer HRD memintamu membuat tampilan layar ponsel yang menampilkan kartu identitas digital dengan:
- Latar belakang abu-abu terang yang bersih.
- Sebuah kartu putih elegan di tengah layar.
- Teks nama lengkapmu dengan huruf tebal.
- Teks divisi "Mobile Engineering Intern" dengan warna biru profesional.
- Garis pembatas kecil yang rapi.

```
       +------------------------------------+
       |          LAYAR SMARTPHONE          |
       |                                    |
       |     +------------------------+     |
       |     |     [ KARTU PUTIH ]    |     |
       |     |                        |     |
       |     |     ALVIN PRATAMA      |     |
       |     | ---------------------- |     |
       |     | Mobile Frontend Intern |     |
       |     | Google Developer Group |     |
       |     +------------------------+     |
       |                                    |
       +------------------------------------+
```
<div class="image-caption"><strong>Gambar 1.2:</strong> Sketsa Wireframe Target Antarmuka Kartu Pengenal Karyawan Magang (Intern ID Badge).</div>

### Kode Solusi Lengkap (Bisa Langsung Dijalankan):

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const InternBadgeApp());
}

class InternBadgeApp extends StatelessWidget {
  const InternBadgeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: const Color(0xFFF0F4F8), // Abu-abu kebiruan modern
        body: Center(
          child: Container(
            padding: const EdgeInsets.all(24.0),
            margin: const EdgeInsets.symmetric(horizontal: 32.0),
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
              mainAxisSize: MainAxisSize.min, // Bungkus pas sesuai isi konten
              children: [
                Icon(
                  Icons.badge_rounded,
                  size: 64,
                  color: Color(0xFF02569B), // Warna biru khas Flutter
                ),
                SizedBox(height: 16),
                Text(
                  'ALVIN PRATAMA',
                  style: TextStyle(
                    fontSize: 22,
                    fontWeight: FontWeight.w800,
                    letterSpacing: 1.2,
                    color: Color(0xFF1E293B),
                  ),
                ),
                SizedBox(height: 6),
                Text(
                  'Mobile Front-End Intern',
                  style: TextStyle(
                    fontSize: 14,
                    fontWeight: FontWeight.w600,
                    color: Color(0xFF02569B),
                  ),
                ),
                SizedBox(height: 4),
                Text(
                  'ID Karyawan: ENG-2026-089',
                  style: TextStyle(
                    fontSize: 12,
                    color: Color(0xFF64748B),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```

### Pelajaran Berharga dari Misi 1:
1. `Container` bertindak seperti kartu amplop fisik: memiliki batas sudut melengkung (`borderRadius`) dan bayangan lembut di belakangnya (`boxShadow`).
2. `SizedBox(height: 16)` adalah cara elegan di Flutter untuk memberikan jarak napas vertikal antar teks, tanpa perlu perhitungan margin yang rumit.
3. `mainAxisSize: MainAxisSize.min` mencegah kartu memanjang secara serakah dari atas sampai bawah layar. Kartu hanya memakan ruang secukupnya sesuai isi di dalamnya.

<div class="page-break"></div>

---

# BAB 2: KERANGKA RUMAH APLIKASI – SCAFFOLD & SAFEAREA

## 2.1 Sketsa Visual: Cetak Biru Gedung Bertingkat

Bayangkan ketika seorang insinyur bangunan merancang sebuah rumah modern, ada bagian-bagian baku yang selalu disiapkan:

```
    +-------------------------------------------------------------+
    | [StatusBar]  09:41 AM                   Battery: 100% [!]   | <--- Area Terlarang (Notch)
    +=============================================================+
    | [AppBar]     (<-)  MENU KEDAI KOPI ARTISAN        (Cart)    | <--- Atap / Header Halaman
    +-------------------------------------------------------------+
    |                                                             |
    | [Body]                                                      |
    |                                                             |
    |         Tempat Seluruh Konten Utama Aplikasi Berada         |
    |         (Gambar produk, teks deskripsi, daftar menu)        |
    |                                                             |
    |                                                             |
    |                                         +-----------------+ |
    |                                         | [FAB]           | |
    |                                         | Tombol Bundar + | | <--- Floating Action Button
    |                                         +-----------------+ |
    +=============================================================+
    | [BottomNav]  [Beranda]     [Pencarian]     [Pesanan Saya]   | <--- Lantai / Footer Navigasi
    +-------------------------------------------------------------+
    | [HomeBar]                 ======                            | <--- Area Gesek Bawah iPhone
    +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 2.1:</strong> Cetak Biru Arsitektur Rumah Aplikasi: Anatomi Penempatan Slot Komponen Scaffold dan Zona Aman SafeArea.</div>

---

## 2.2 Cerita Analogi: Menjinakkan Poni HP (Notch & Dynamic Island)

Pernahkah kamu melihat orang yang memasang jam dinding antik tepat di balik balok kayu atap yang menonjol ke bawah? Angka 12 pada jam tersebut akhirnya tertutup balok dan tidak bisa dibaca oleh siapapun. Menyebalkan, bukan?

Hal memalukan seperti ini sering terjadi pada pengembang mobile pemula! 

Ponsel zaman sekarang tidak lagi memiliki layar berbentuk persegi panjang polos seperti papan tulis sekolah. Handphone modern memiliki:
- **Kamera Poni (Notch)** di atas layar.
- **Pulau Dinamis (Dynamic Island)** pada iPhone terbaru.
- **Kamera Lubang Jarum (Punch Hole Camera)** di tengah atau pojok.
- **Garis Navigasi Gesek (Home Indicator Bar)** di bagian paling bawah layar iPhone atau Android modern.

Jika kamu hanya menaruh teks di pojok kiri atas secara sembarangan, teks judul aplikasimu akan **tertusuk oleh lubang kamera depan** atau terpotong oleh lengkungan sudut fisik ponsel!

### Sang Penjaga Wilayah: `SafeArea`

Flutter memiliki sebuah widget malaikat pelindung bernama **`SafeArea`**.

Bayangkan `SafeArea` seperti seorang asisten sutradara yang bertugas memegang meteran pengaman. Dia melihat ke layar smartphone pengguna, mendeteksi di mana letak poni kamera dan garis gesek bawah, lalu secara otomatis mendorong seluruh konten aplikasimu ke **zona aman yang bebas hambatan**.

```dart
// TULISAN INI AKAN AMAN DARI TUSUKAN KAMERA DEPAN:
SafeArea(
  child: Text('Judul Saya Sekarang Terlihat Utuh & Nyaman!'),
)
```

---

## 2.3 Mengenal Komponen Rangka: `Scaffold`

Jika `MaterialApp` adalah surat izin mendirikan bangunan, maka **`Scaffold`** adalah pondasi tiang pancang fisik dari rumah tersebut.

`Scaffold` adalah widget standar yang menyediakan slot-slot arsitektur yang sudah diakui di seluruh dunia industri mobile:

1. **`appBar`**: Slot bagian paling atas layar. Biasanya berisi tombol kembali (*back button*), judul halaman, dan tombol aksi cepat seperti lonceng notifikasi atau keranjang belanja.
2. **`body`**: Ruang tamu utama yang sangat luas. Di sinilah 90% waktu hidupmu sebagai front-end engineer dihabiskan untuk merakit konten tampilan.
3. **`floatingActionButton` (FAB)**: Tombol bundar melayang yang menjadi bintang utama layar. Biasanya digunakan untuk aksi yang paling penting, seperti: tombol "Tambah Catatan Baru", "Kirim Pesan", atau "Mulai Order".
4. **`bottomNavigationBar`**: Rak menu di bagian bawah jempol pengguna untuk berpindah-pindah antar ruangan utama (misal: Beranda, Favorit, Profil).
5. **`drawer`**: Pintu laci rahasia yang tersembunyi di sisi kiri layar, yang akan meluncur keluar saat pengguna mengklik ikon hamburger tiga garis.

---

## 2.4 Properti Kunci Scaffold dalam Kode

Mari kita lihat bagaimana slot-slot tersebut dituliskan secara harmonis:

```dart
Scaffold(
  // 1. Atap Halaman
  appBar: AppBar(
    title: const Text('Katalog Produk'),
    backgroundColor: Colors.white,
    foregroundColor: Colors.black87,
    elevation: 0, // Menghilangkan bayangan garis tebal agar terlihat minimalis
    actions: [
      IconButton(
        icon: const Icon(Icons.notifications_none_rounded),
        onPressed: () {},
      ),
    ],
  ),

  // 2. Ruang Tamu Utama
  body: const SafeArea(
    child: Center(
      child: Text('Konten Anda Ditampilkan di Sini'),
    ),
  ),

  // 3. Tombol Melayang
  floatingActionButton: FloatingActionButton(
    backgroundColor: const Color(0xFF02569B),
    onPressed: () {},
    child: const Icon(Icons.add, color: Colors.white),
  ),

  // 4. Lantai Navigasi
  bottomNavigationBar: BottomNavigationBar(
    currentIndex: 0,
    selectedItemColor: const Color(0xFF02569B),
    items: const [
      BottomNavigationBarItem(
        icon: Icon(Icons.home_filled),
        label: 'Beranda',
      ),
      BottomNavigationBarItem(
        icon: Icon(Icons.search),
        label: 'Cari',
      ),
      BottomNavigationBarItem(
        icon: Icon(Icons.person_outline),
        label: 'Profil',
      ),
    ],
  ),
);
```

---

## 2.5 Misi Magang 2: Merancang Halaman Depan "Artisan Coffee House"

### Target Tampilan yang Diinginkan:
Senior Engineer di timmu memintamu membuat kerangka layar utama untuk aplikasi kedai kopi internal perusahaan. Desain harus memiliki:
- AppBar elegan dengan ucapan selamat pagi dan avatar profil pengguna di pojok kanan.
- Bagian body yang bersih menyambut barista magang dengan kartu promo spesial.
- Floating Action Button bundar bergambar cangkir kopi untuk memesan cepat.
- Bottom Navigation Bar dengan 3 tab: Menu, Promo, dan Akun.

```
 +-------------------------------------------------------------+
 | [Pagi,] Alvin sang Barista                     ( Avatar )   |
 |                                                             |
 | +---------------------------------------------------------+ |
 | | PROMO DISKON MAGANG 40%                                 | |
 | | Racikan Espresso Arabica Specialty                      | |
 | +---------------------------------------------------------+ |
 |                                                             |
 | Menu Pilihan Hari Ini                                       |
 |                                                             |
 |                                         [ (☕) Pesan Cepat ]|
 | =========================================================== |
 |    [ Kedai ]                [ Voucher ]          [ Pesanan ]|
 +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 2.2:</strong> Sketsa Wireframe Desain Halaman Depan Artisan Coffee House dengan Scaffold Lengkap.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const CoffeeShopApp());
}

class CoffeeShopApp extends StatelessWidget {
  const CoffeeShopApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        fontFamily: 'sans-serif',
        useMaterial3: true,
      ),
      home: const CoffeeHomeScreen(),
    );
  }
}

class CoffeeHomeScreen extends StatelessWidget {
  const CoffeeHomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF9F6F0), // Warna krem lembut khas kafe
      appBar: AppBar(
        backgroundColor: const Color(0xFFF9F6F0),
        elevation: 0,
        centerTitle: false,
        title: const Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Selamat Pagi,',
              style: TextStyle(fontSize: 13, color: Color(0xFF8C7A6B)),
            ),
            Text(
              'Alvin sang Barista ☕',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                color: Color(0xFF3E2723), // Cokelat espresso pekat
              ),
            ),
          ],
        ),
        actions: [
          Container(
            margin: const EdgeInsets.only(right: 16),
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              border: Border.all(color: const Color(0xFF6F4E37), width: 1.5),
            ),
            child: const CircleAvatar(
              radius: 18,
              backgroundColor: Color(0xFFD7CCC8),
              child: Icon(Icons.person, color: Color(0xFF4E342E)),
            ),
          ),
        ],
      ),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Banner Promo Spesial Kafe
              Container(
                width: double.infinity,
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  gradient: const LinearGradient(
                    colors: [Color(0xFF4A2C2A), Color(0xFF2E1A18)],
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                  ),
                  borderRadius: BorderRadius.circular(20),
                  boxShadow: [
                    BoxShadow(
                      color: const Color(0xFF4A2C2A).withOpacity(0.3),
                      blurRadius: 12,
                      offset: const Offset(0, 6),
                    ),
                  ],
                ),
                child: const Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'PROMO DISKON MAGANG 40%',
                      style: TextStyle(
                        color: Color(0xFFFFCC80),
                        fontWeight: FontWeight.bold,
                        fontSize: 12,
                        letterSpacing: 1.1,
                      ),
                    ),
                    SizedBox(height: 8),
                    Text(
                      'Racikan Espresso\nArabica Specialty',
                      style: TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.w800,
                        fontSize: 20,
                        height: 1.3,
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 24),
              const Text(
                'Menu Pilihan Hari Ini',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.w700,
                  color: Color(0xFF3E2723),
                ),
              ),
            ],
          ),
        ),
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () {},
        backgroundColor: const Color(0xFF6F4E37),
        icon: const Icon(Icons.coffee, color: Colors.white),
        label: const Text(
          'Pesan Cepat',
          style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
        ),
      ),
      bottomNavigationBar: BottomNavigationBar(
        elevation: 8,
        backgroundColor: Colors.white,
        selectedItemColor: const Color(0xFF6F4E37),
        unselectedItemColor: Colors.grey,
        currentIndex: 0,
        items: const [
          BottomNavigationBarItem(
            icon: Icon(Icons.local_cafe_rounded),
            label: 'Kedai',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.discount_rounded),
            label: 'Voucher',
          ),
          BottomNavigationBarItem(
            icon: Icon(Icons.receipt_long_rounded),
            label: 'Pesanan',
          ),
        ],
      ),
    );
  }
}
```

### Evaluasi Mentor:
Perhatikan bagaimana `Column` di dalam `appBar` memungkinkan kita membuat teks dua baris (sapaan kecil dan nama besar) secara sangat rapi. Ini adalah trik rahasia para senior yang membuat aplikasi terlihat seperti buatan studio desain kelas atas!

<div class="page-break"></div>

---

# BAB 3: FONDASI LAYOUT 1 DIMENSI – KEAJAIBAN ROW & COLUMN

## 3.1 Sketsa Visual: Rak Buku Vertikal vs Gantungan Baju Horizontal

Semua antarmuka aplikasi di dunia ini, mulai dari halaman chat WhatsApp hingga katalog belanja Tokopedia, sebenarnya hanyalah kumpulan elemen yang berbaris ke samping atau bertumpuk ke bawah:

```
               [ ROW (BARIS HORIZONTAL) ]
 Sumbu Utama (MainAxis): Mengalir dari KIRI ke KANAN (──►)
 Sumbu Silang (CrossAxis): Mengalir dari ATAS ke BAWAH (│)
 +---------------------------------------------------------+
 |  +----------+      +----------+      +----------+       |
 |  |  KOTAK 1 |  ──► |  KOTAK 2 |  ──► |  KOTAK 3 |       |
 |  +----------+      +----------+      +----------+       |
 +---------------------------------------------------------+

              [ COLUMN (KOLOM VERTIKAL) ]
 Sumbu Utama (MainAxis): Mengalir dari ATAS ke BAWAH (▼)
 Sumbu Silang (CrossAxis): Mengalir dari KIRI ke KANAN (──►)
 +-------------------------------------+
 |  +-------------------------------+  |
 |  |            KOTAK 1            |  |
 |  +-------------------------------+  |
 |                 │                   |
 |                 ▼                   |
 |  +-------------------------------+  |
 |  |            KOTAK 2            |  |
 |  +-------------------------------+  |
 |                 │                   |
 |                 ▼                   |
 |  +-------------------------------+  |
 |  |            KOTAK 3            |  |
 |  +-------------------------------+  |
 +-------------------------------------+
```
<div class="image-caption"><strong>Gambar 3.1:</strong> Perbandingan Sumbu Utama (Main Axis) dan Sumbu Silang (Cross Axis) pada Widget Row dan Column.</div>

---

## 3.2 Analogi & Navigasi: Menemukan Arah dengan Dua Sumbu (Axis)

Banyak pemula tersesat dan kepalanya pusing ketika mencoba mengatur posisi tombol ke tengah atau ke pinggir. Penyebabnya satu: mereka bingung membedakan antara **MainAxisAlignment** dan **CrossAxisAlignment**.

Mari kita buat analogi yang tidak akan pernah kamu lupakan seumur hidup:

### 1. Gantungan Baju di Lemari (Analogi `Row`):
Pipa gantungan baju membentang secara **horizontal dari kiri ke kanan**. Jika kamu menggeser-geser baju ke arah kiri, tengah, atau kanan, kamu sedang menggeser baju di **jalur pipa utamanya (Main Axis)**.
- Maka pada `Row`: `MainAxisAlignment` mengatur posisi **Horizontal** (Kiri, Tengah, Kanan, atau Disebar Merata).
- Sedangkan tiang penyangga lemari berdiri tegak dari atas ke bawah. Itulah **sumbu silang (Cross Axis)**. Maka pada `Row`, `CrossAxisAlignment` mengatur posisi **Vertikal** (Atas, Tengah tinggi, atau Bawah).

### 2. Tumpukan Kardus di Gudang (Analogi `Column`):
Jika kamu menumpuk kardus mie instan, kardus ditumpuk **dari lantai ke atas langit-langit (Vertikal)**. Arah tumpukan ini adalah **jalur utamanya (Main Axis)**.
- Maka pada `Column`: `MainAxisAlignment` mengatur posisi **Vertikal** (Atas, Tengah, Bawah).
- Sedangkan lebar ruang gudang ke samping adalah **sumbu silangnya (Cross Axis)**. Maka pada `Column`, `CrossAxisAlignment` mengatur posisi **Horizontal** (Rata Kiri, Rata Tengah, atau Rata Kanan).

### Tabel Kompas Sakti:

| Widget | Sumbu Utama (`MainAxisAlignment`) | Sumbu Silang (`CrossAxisAlignment`) |
| :--- | :--- | :--- |
| **`Row`** | Bergerak **Horizontal** (Kiri ◄──► Kanan) | Bergerak **Vertikal** (Atas ▲▼ Bawah) |
| **`Column`** | Bergerak **Vertikal** (Atas ▲▼ Bawah) | Bergerak **Horizontal** (Kiri ◄──► Kanan) |

---

## 3.3 Mengapa Layar Meledak? Penyakit Garis Belang Kuning-Hitam

Sebagai anak magang, kamu pasti akan berteriak panik saat pertama kali melihat layar HP ponselmu tiba-tiba dihiasi oleh **garis belang miring berwarna kuning dan hitam** seperti pita garis polisi di tempat kejadian perkara (*crime scene*):

```
 +-----------------------------------------------------------+
 | [FOTO]  Nama Barang: Sepatu Lari Olahraga Pria Ukuran /// | <--- GAGAL!
 |                                                       /// |
 |                                    GARIS BELANG KUNING/// |
 +-----------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 3.2:</strong> Visualisasi Tampilan Rusak Akibat RenderFlex Overflow (Garis Belang Kuning-Hitam).</div>

### Apa yang Sebenarnya Terjadi?
Bayangkan kamu punya kursi mobil berkapasitas 3 orang, tetapi kamu memaksa mendudukkan 5 orang pria bertubuh besar ke dalam kursi tersebut secara bersamaan. Kursi tersebut tidak cukup!

Di Flutter, secara bawaan, widget `Row` dan `Column` tidak memiliki kemampuan untuk membatasi ukuran anak-anaknya secara otomatis jika anak tersebut meminta ruang yang lebih panjang daripada lebar layar smartphone. 

---

## 3.4 Pasukan Penyelamat: `Expanded`, `Flexible`, dan `Spacer`

Untuk menyembuhkan penyakit garis belang kuning-hitam di atas selamanya, Flutter menyediakan 3 serangkai widget penyelamat:

### 1. `Expanded`: Sang Peregang Fleksibel
Bungkuslah widget teksmu yang panjang dengan `Expanded`. 

Widget `Expanded` berkata pada teks: *"Hei Teks, jangan serakah memanjang ke luar layar! Gunakan saja sisa ruang kosong yang masih tersedia di dalam baris ini. Kalau tidak cukup, lipat kalimatmu ke baris kedua di bawahnya (auto wrap)!"*

```dart
Row(
  children: [
    const Icon(Icons.info),
    const SizedBox(width: 8),
    // PENYELAMAT OVERFLOW:
    Expanded(
      child: Text(
        'Kalimat yang sangat panjang ini tidak akan pernah membuat layar meledak lagi karena sudah dilindungi oleh widget Expanded!',
      ),
    ),
  ],
)
```

### 2. `Spacer`: Pegas Pendorong Otomatis
Gunakan **`Spacer()`**! Widget ini bertindak seperti pegas elastis yang mendorong elemen di sebelah kirinya sejauh mungkin ke kiri dan mendorong elemen di kanannya sejauh mungkin ke kanan.

```dart
Row(
  children: [
    const Text('Pengaturan Notifikasi'),
    const Spacer(), // Mendorong switch ke pojok kanan terjauh!
    Switch(value: true, onChanged: (val) {}),
  ],
)
```

---

## 3.5 Misi Magang 3: Membangun Kartu Statistik Profil Pengguna

### Target Tampilan yang Diinginkan:
Lead Designer di kantor memberikan tiket tugas (Jira Ticket) untuk merakit komponen **User Stat Card** dengan spesifikasi:
- Baris atas: Foto profil bulat, nama pengguna tebal, badge "Verified" biru, dan tombol "Follow" di pojok kanan.
- Garis tipis pemisah.
- Baris bawah: Tiga kolom statistik yang terbagi simetris (Postingan, Pengikut, Mengikuti).

```
 +-------------------------------------------------------------+
 |  (Foto)  Alvin Pratama [V]                      [ Follow ]  |
 |          Software Engineer Intern                           |
 |  ---------------------------------------------------------  |
 |       142                  12.5k                428         |
 |    Postingan              Pengikut           Mengikuti      |
 +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 3.3:</strong> Wireframe Kartu Statistik Profil Pengguna Tiga Kolom Seimbang dengan Widget Expanded.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const ProfileCardApp());
}

class ProfileCardApp extends StatelessWidget {
  const ProfileCardApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Color(0xFFF1F5F9),
        body: Center(
          child: Padding(
            padding: EdgeInsets.all(16.0),
            child: ModernProfileCard(),
          ),
        ),
      ),
    );
  }
}

class ModernProfileCard extends StatelessWidget {
  const ModernProfileCard({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(24),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.06),
            blurRadius: 20,
            offset: const Offset(0, 8),
          ),
        ],
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          // 1. Baris Informasi Profil Atas
          Row(
            children: [
              // Avatar Pengguna
              Container(
                width: 56,
                height: 56,
                decoration: const BoxDecoration(
                  shape: BoxShape.circle,
                  color: Color(0xFF02569B),
                ),
                child: const Center(
                  child: Text(
                    'AP',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: 20,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 14),

              // Detail Nama & Gelar
              const Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Flexible(
                          child: Text(
                            'Alvin Pratama',
                            style: TextStyle(
                              fontSize: 17,
                              fontWeight: FontWeight.w800,
                              color: Color(0xFF0F172A),
                            ),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                        SizedBox(width: 4),
                        Icon(
                          Icons.verified_rounded,
                          color: Color(0xFF0284C7),
                          size: 18,
                        ),
                      ],
                    ),
                    SizedBox(height: 4),
                    Text(
                      'Front-End Mobile Intern',
                      style: TextStyle(
                        fontSize: 13,
                        color: Color(0xFF64748B),
                        fontWeight: FontWeight.w500,
                      ),
                    ),
                  ],
                ),
              ),

              // Tombol Follow
              ElevatedButton(
                onPressed: () {},
                style: ElevatedButton.styleFrom(
                  backgroundColor: const Color(0xFF02569B),
                  foregroundColor: Colors.white,
                  elevation: 0,
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
                child: const Text(
                  'Ikuti',
                  style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700),
                ),
              ),
            ],
          ),

          const SizedBox(height: 20),
          const Divider(color: Color(0xFFF1F5F9), thickness: 1.5),
          const SizedBox(height: 12),

          // 2. Baris Tiga Statistik Simetris
          Row(
            children: [
              _buildStatItem('Postingan', '142'),
              _buildVerticalDivider(),
              _buildStatItem('Pengikut', '12.8k'),
              _buildVerticalDivider(),
              _buildStatItem('Mengikuti', '340'),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildStatItem(String label, String value) {
    return Expanded(
      child: Column(
        children: [
          Text(
            value,
            style: const TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.w800,
              color: Color(0xFF0F172A),
            ),
          ),
          const SizedBox(height: 4),
          Text(
            label,
            style: const TextStyle(
              fontSize: 12,
              color: Color(0xFF94A3B8),
              fontWeight: FontWeight.w500,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildVerticalDivider() {
    return Container(
      height: 28,
      width: 1.2,
      color: const Color(0xFFE2E8F0),
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 4: KOTAK AJAIB & DUNIA BERLAPIS – CONTAINER & STACK

## 4.1 Sketsa Visual: Kotak Kado Berlapis & Stiker di Atas Jaket

Di bab sebelumnya, kita telah belajar menaruh widget secara berbaris ke samping atau ke bawah. Namun bagaimana jika kita ingin menaruh sebuah widget **tepat menumpuk di atas widget lain**?

```
               [ CONTAINER: WADAH KOTAK KADO SERBAGUNA ]
       +-------------------------------------------------------+
       | MARGIN (Jarak luar dari kotak ke tetangga)            |
       |    +---------------------------------------------+    |
       |    | BORDER (Tepian bingkai garis terluar)       |    |
       |    |    +-----------------------------------+    |    |
       |    |    | PADDING (Jarak dalam ke isi)      |    |    |
       |    |    |    +-------------------------+    |    |    |
       |    |    |    |      KONTEN / CHILD     |    |    |    |
       |    |    |    |  (Teks, Gambar, Ikon)   |    |    |    |
       |    |    |    +-------------------------+    |    |    |
       |    |    +-----------------------------------+    |    |
       |    +---------------------------------------------+    |
       +-------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 4.1:</strong> Anatomi Struktur Box Model pada Widget Container: Hubungan Margin, Border, Padding, dan Konten.</div>

```
             [ STACK & POSITIONED: SISTEM TUMPUKAN LAPISAN ]
       Sumbu Z (Menatap ke arah mata pengguna / Kedalaman Layar)

       Lapisan 3 (Paling Atas) : [ Badge Diskon 50% ]  <-- Positioned(top: 8, right: 8)
                                        │
       Lapisan 2 (Tengah)      : [ Lapisan Bayangan Gelap ]
                                        │
       Lapisan 1 (Paling Bawah): [ Foto Produk Sepatu ] <-- Menutupi seluruh alas
```
<div class="image-caption"><strong>Gambar 4.2:</strong> Sistem Penumpukan Tiga Dimensi Sumbu Z Menggunakan Widget Stack dan Positioned.</div>

---

## 4.2 Analogi & Filosofi: Wadah Serbaguna `Container`

Jika diibaratkan peralatan dapur, **`Container`** adalah pisau lipat tentara Swiss (*Swiss Army Knife*).

Di dalam sebuah `Container`, kamu bisa sekaligus mengatur:
1. **Lebar & Tinggi (`width` dan `height`)**: Mengunci ukuran kotak secara presisi.
2. **Margin vs Padding**:
   - **Margin**: Jarak antara kotakmu dengan kotak orang lain di sekitarnya.
   - **Padding**: Jarak antara dinding dalam kotakmu dengan isi barang di dalamnya.
3. **Dekorasi (`BoxDecoration`)**: Seni menghias kotak dengan warna latar, sudut tumpul melengkung (*border radius*), bayangan jatuh (*drop shadow*), hingga perpaduan warna pelangi (*gradient*).

> [!WARNING]
> **Jebakan Batman Pemula**:  
> Jika kamu sudah menggunakan properti `decoration: BoxDecoration(color: Colors.blue)`, kamu **dilarang keras** menulis properti `color: Colors.blue` di luar `BoxDecoration` pada Container yang sama.

---

## 4.3 Dekorasi Elegan dengan `BoxDecoration`

```dart
Container(
  width: 300,
  height: 180,
  padding: const EdgeInsets.all(20),
  decoration: BoxDecoration(
    gradient: const LinearGradient(
      colors: [Color(0xFF1E3A8A), Color(0xFF3B82F6)],
      begin: Alignment.topLeft,
      end: Alignment.bottomRight,
    ),
    borderRadius: BorderRadius.circular(20),
    boxShadow: [
      BoxShadow(
        color: const Color(0xFF1E3A8A).withOpacity(0.35),
        blurRadius: 18,
        spreadRadius: 1,
        offset: const Offset(0, 10),
      ),
    ],
    border: Border.all(
      color: Colors.white.withOpacity(0.2),
      width: 1.5,
    ),
  ),
  child: const Text(
    'Kartu Eksklusif',
    style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
  ),
)
```

---

## 4.4 Menguasai Dunia 3 Dimensi: `Stack` & `Positioned`

Bayangkan kamu sedang mengenakan jaket denim. Di bagian dada kiri jaket, kamu menyematkan sebuah pin bros logam kecil. Pin tersebut berada **menempel dan menindih** kain jaket tepat pada koordinat tertentu.

Itulah fungsi **`Stack`**! `Stack` menumpuk anak-anaknya dari urutan pertama (paling bawah di lantai) hingga anak terakhir (paling atas di permukaan mata).

---

## 4.5 Misi Magang 4: Merancang Kartu Kredit Digital Neumorphic / Glassmorphism

### Target Tampilan yang Diinginkan:
Tim FinTech di perusahaan menantangmu membuat tampilan kartu debit/kredit digital interaktif dengan:
- Latar belakang gradien biru gelap ke ungu metalik.
- Chip kartu pintar emas di pojok kiri atas.
- Badge status *"ACTIVE CARD"* melayang di pojok kanan atas dengan efek transparan berkilau.
- Nomor kartu berspasi indah: `•••• •••• •••• 8829`.
- Nama pemilik kartu dan tanggal kedaluwarsa di baris bawah.

```
 +---------------------------------------------------------------+
 |  [ CHIP EMAS ]                             (•) ACTIVE CARD    |
 |                                                               |
 |            4532   ••••   ••••   8829                          |
 |                                                               |
 |  NAMA PEMEGANG KARTU                           BERLAKU S/D    |
 |  ALVIN PRATAMA                                 12/29          |
 +---------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 4.3:</strong> Wireframe Desain Kartu Kredit Digital Mewah dengan Stack dan Efek Glassmorphism.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const DigitalCardApp());
}

class DigitalCardApp extends StatelessWidget {
  const DigitalCardApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Color(0xFF0F172A),
        body: Center(
          child: Padding(
            padding: EdgeInsets.all(20.0),
            child: PremiumCreditCard(),
          ),
        ),
      ),
    );
  }
}

class PremiumCreditCard extends StatelessWidget {
  const PremiumCreditCard({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      height: 220,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(24),
        boxShadow: [
          BoxShadow(
            color: const Color(0xFF6366F1).withOpacity(0.3),
            blurRadius: 25,
            offset: const Offset(0, 12),
          ),
        ],
      ),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(24),
        child: Stack(
          children: [
            Container(
              decoration: const BoxDecoration(
                gradient: LinearGradient(
                  colors: [Color(0xFF1E1B4B), Color(0xFF312E81), Color(0xFF4338CA)],
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                ),
              ),
            ),
            Positioned(
              right: -40,
              top: -40,
              child: Container(
                width: 180,
                height: 180,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: Colors.white.withOpacity(0.06),
                ),
              ),
            ),
            Positioned(
              right: 40,
              bottom: -60,
              child: Container(
                width: 140,
                height: 140,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: const Color(0xFF818CF8).withOpacity(0.12),
                ),
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(24.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Container(
                        width: 44,
                        height: 32,
                        decoration: BoxDecoration(
                          color: const Color(0xFFEAB308),
                          borderRadius: BorderRadius.circular(6),
                          gradient: const LinearGradient(
                            colors: [Color(0xFFFDE047), Color(0xFFCA8A04)],
                            begin: Alignment.topLeft,
                            end: Alignment.bottomRight,
                          ),
                        ),
                        child: const Icon(Icons.nfc, color: Color(0xFF713F12), size: 22),
                      ),
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                        decoration: BoxDecoration(
                          color: Colors.white.withOpacity(0.12),
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(color: Colors.white.withOpacity(0.2)),
                        ),
                        child: const Row(
                          children: [
                            CircleAvatar(radius: 3, backgroundColor: Color(0xFF4ADE80)),
                            SizedBox(width: 6),
                            Text(
                              'ACTIVE',
                              style: TextStyle(
                                color: Colors.white,
                                fontSize: 11,
                                fontWeight: FontWeight.bold,
                                letterSpacing: 1.0,
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                  const Text(
                    '4532  ••••  ••••  8829',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: 21,
                      fontWeight: FontWeight.w600,
                      letterSpacing: 2.2,
                      fontFamily: 'monospace',
                    ),
                  ),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      _buildCardLabel('CARD HOLDER', 'ALVIN PRATAMA'),
                      _buildCardLabel('EXPIRES', '08/29'),
                    ],
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildCardLabel(String title, String value) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          title,
          style: TextStyle(
            color: Colors.white.withOpacity(0.5),
            fontSize: 9,
            fontWeight: FontWeight.w600,
            letterSpacing: 1.1,
          ),
        ),
        const SizedBox(height: 3),
        Text(
          value,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 14,
            fontWeight: FontWeight.bold,
            letterSpacing: 0.8,
          ),
        ),
      ],
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 5: MENJINAKKAN KONTEN PANJANG – LISTVIEW & GRIDVIEW

## 5.1 Sketsa Visual: Gulungan Papirus vs Ban Berjalan Pabrik Cerdas

Ketika aplikasi kita memiliki 1.000 data barang yang harus ditampilkan, bagaimana cara smartphone menanganinya tanpa kehabisan memori RAM?

```
         [ COLUMN BIASA ]                     [ LISTVIEW.BUILDER (CERDAS) ]
     (Memaksa memuat semua)                  (Hanya memuat yang terlihat di layar)

   +--------------------------+              +--------------------------+
   | Item 1 (Ada di Memori)   |              | Item 1 (Sedang Dilihat)  | ◄── Dibuat di RAM
   | Item 2 (Ada di Memori)   |              | Item 2 (Sedang Dilihat)  | ◄── Dibuat di RAM
   | Item 3 (Ada di Memori)   |              | Item 3 (Sedang Dilihat)  | ◄── Dibuat di RAM
   +==========================+              +==========================+
   | Layar Habis! OVERFLOW!   |              | Layar Smartphone         |
   | Item 4 s/d 1000 tetap    |              +==========================+
   | dipaksa dibuat di RAM    |              | Item 4 s/d 1000 :        |
   | sampai aplikasi CRASH!   |              | BELUM DIBUAT SAMA SEKALI!|
   +--------------------------+              | (Hemat Memori 99%!)      |
                                             +--------------------------+
```
<div class="image-caption"><strong>Gambar 5.1:</strong> Perbandingan Efisiensi Memori RAM Antara Column Statis vs ListView.builder dengan Konsep Virtualisasi.</div>

---

## 5.2 Analogi: Mengapa `Column` Biasa Tidak Boleh untuk Konten Panjang?

Bayangkan kamu sedang membaca koran gulung kertas zaman kuno yang panjangnya 50 meter. Jika kamu meletakkan gulungan tersebut di atas meja kecil berukuran 1 meter, gulungan tersebut akan menjuntai ke lantai dan melipat berantakan. 

Widget `Column` didesain untuk menyusun elemen statis yang jumlahnya sedikit dan pasti pas di satu layar. `Column` **tidak memiliki indra peraba gesekan jari**. Dia tidak tahu apa arti gestur *swipe* atau gulir (*scroll*).

---

## 5.3 Rahasia `ListView.builder`: Sistem Ban Berjalan Pabrik

Di Flutter, kita menggunakan prinsip pemuatan malas (*Lazy Loading*):

```dart
ListView.builder(
  itemCount: daftarMenu.length,
  itemBuilder: (context, index) {
    return ItemMenuTile(item: daftarMenu[index]);
  },
)
```

---

## 5.4 GridView: Menata Etalase Produk E-Commerce

Jika `ListView` menyusun barang dalam 1 baris vertikal, `GridView` menyusun katalog 2 kolom atau lebih:

```dart
GridView.builder(
  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
    crossAxisCount: 2,         // Jumlah kolom: 2 kolom ke samping
    crossAxisSpacing: 14,      // Jarak renggang horizontal antar kotak
    mainAxisSpacing: 14,       // Jarak renggang vertikal antar kotak
    childAspectRatio: 0.72,    // Perbandingan lebar vs tinggi kartu produk
  ),
  itemCount: 20,
  itemBuilder: (context, index) {
    return const ProductCard();
  },
)
```

---

## 5.5 Misi Magang 5: Merakit Halaman Menu Restoran & Katalog Makanan

```
 +-------------------------------------------------------------+
 | [Eksplorasi Kuliner]                               ( Cart ) |
 |                                                             |
 | (🔥 Populer)  (🍔 Burger)  (🍕 Pizza)  (🍹 Minuman)         |
 |                                                             |
 | +---------------------------------------------------------+ |
 | | [FOTO]  BURGER SPESIAL                         [ + ]    | |
 | |         Wagyu Truffle Burger Deluxe                     | |
 | |         ★ 4.9 (120+ ulasan)                             | |
 | |         Rp 68.000                                       | |
 | +---------------------------------------------------------+ |
 +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 5.2:</strong> Sketsa Wireframe Halaman Menu Restoran Menggabungkan Kategori Horizontal dan Daftar Menu Vertikal.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const RestaurantApp());
}

class RestaurantApp extends StatelessWidget {
  const RestaurantApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(useMaterial3: true),
      home: const RestaurantMenuScreen(),
    );
  }
}

class RestaurantMenuScreen extends StatelessWidget {
  const RestaurantMenuScreen({super.key});

  final List<String> categories = const [
    '🔥 Populer',
    '🍔 Burger',
    '🍕 Pizza Italia',
    '🍜 Ramen Gurih',
    '🍹 Minuman Dingin',
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFFAFAFA),
      appBar: AppBar(
        backgroundColor: Colors.white,
        elevation: 0,
        title: const Text(
          'Eksplorasi Kuliner',
          style: TextStyle(color: Color(0xFF1E293B), fontWeight: FontWeight.w800),
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.shopping_bag_outlined, color: Color(0xFF1E293B)),
            onPressed: () {},
          ),
        ],
      ),
      body: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const SizedBox(height: 12),
          SizedBox(
            height: 42,
            child: ListView.builder(
              scrollDirection: Axis.horizontal,
              padding: const EdgeInsets.symmetric(horizontal: 16),
              itemCount: categories.length,
              itemBuilder: (context, index) {
                final bool isSelected = index == 0;
                return Container(
                  margin: const EdgeInsets.only(right: 10),
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                  decoration: BoxDecoration(
                    color: isSelected ? const Color(0xFFE11D48) : Colors.white,
                    borderRadius: BorderRadius.circular(20),
                    border: Border.all(
                      color: isSelected ? const Color(0xFFE11D48) : const Color(0xFFE2E8F0),
                    ),
                  ),
                  child: Center(
                    child: Text(
                      categories[index],
                      style: TextStyle(
                        color: isSelected ? Colors.white : const Color(0xFF64748B),
                        fontWeight: FontWeight.w700,
                        fontSize: 13,
                      ),
                    ),
                  ),
                );
              },
            ),
          ),
          const SizedBox(height: 16),
          Expanded(
            child: ListView.separated(
              padding: const EdgeInsets.all(16),
              itemCount: 6,
              separatorBuilder: (context, index) => const SizedBox(height: 14),
              itemBuilder: (context, index) {
                return _buildFoodItemCard(
                  title: 'Wagyu Truffle Burger Deluxe #$index',
                  category: 'Burger Spesial',
                  price: 'Rp 68.000',
                  rating: '4.9 (120+ ulasan)',
                );
              },
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildFoodItemCard({
    required String title,
    required String category,
    required String price,
    required String rating,
  }) {
    return Container(
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.04),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: Row(
        children: [
          Container(
            width: 85,
            height: 85,
            decoration: BoxDecoration(
              color: const Color(0xFFFFE4E6),
              borderRadius: BorderRadius.circular(12),
            ),
            child: const Icon(
              Icons.lunch_dining_rounded,
              color: Color(0xFFE11D48),
              size: 44,
            ),
          ),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  category.toUpperCase(),
                  style: const TextStyle(
                    fontSize: 10,
                    fontWeight: FontWeight.w700,
                    color: Color(0xFFE11D48),
                    letterSpacing: 0.8,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  title,
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.bold,
                    color: Color(0xFF0F172A),
                  ),
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                ),
                const SizedBox(height: 4),
                Row(
                  children: [
                    const Icon(Icons.star_rounded, size: 16, color: Color(0xFFF59E0B)),
                    const SizedBox(width: 4),
                    Text(
                      rating,
                      style: const TextStyle(fontSize: 11, color: Color(0xFF64748B)),
                    ),
                  ],
                ),
                const SizedBox(height: 6),
                Text(
                  price,
                  style: const TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w800,
                    color: Color(0xFF0F172A),
                  ),
                ),
              ],
            ),
          ),
          Container(
            decoration: BoxDecoration(
              color: const Color(0xFFE11D48),
              borderRadius: BorderRadius.circular(10),
            ),
            child: IconButton(
              icon: const Icon(Icons.add, color: Colors.white, size: 20),
              onPressed: () {},
              constraints: const BoxConstraints(minWidth: 36, minHeight: 36),
              padding: EdgeInsets.zero,
            ),
          ),
        ],
      ),
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 6: JIWA DARI DESAIN – TIPOGRAFI, WARNA, & GAMBAR

## 6.1 Sketsa Visual: Butik Busana & Palet Warna Seniman

Aplikasi yang fungsional tetapi buruk rupa akan segera di-uninstall oleh pengguna. Sebaliknya, aplikasi yang memanjakan mata akan membangun kepercayaan dan loyalitas pengguna:

```
        +-----------------------------------------------------------+
        |                 KOMPOSISI VISUAL KELAS DUNIA              |
        |                                                           |
        |  [ TIPOGRAFI ]          [ GAMBAR & ASSET ]     [ WARNA ]  |
        |  Hirarki Ukuran Huruf:  BoxFit Mode:           Material 3 |
        |  - Headline (Besar)     - Cover (Penuh pas)    Color      |
        |  - Title (Penjelas)     - Contain (Utuh)       Scheme     |
        |  - Body (Kenyamanan)    - Fill (Distorsi)                 |
        |  - Caption (Detail)                                       |
        +-----------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 6.1:</strong> Tiga Pilar Visual Desain Front-End: Hirarki Tipografi, Penanganan Gambar Presisi, dan Palet Warna Material 3.</div>

---

## 6.2 Tipografi yang Berbicara: Hirarki Teks & Gaya Tulisan

Dalam panduan **Material Design 3**, tipe teks dikelompokkan menjadi skala yang terstandarisasi:
- **Display**: Sangat besar, untuk angka skor game atau halaman pembuka splash screen.
- **Headline**: Judul utama pada halaman artikel.
- **Title**: Judul kartu produk atau nama section menu.
- **Body**: Teks paragraf panjang yang nyaman dibaca berlama-lama tanpa membuat mata lelah.
- **Label**: Tulisan kecil pada tombol, chip, atau badge status.

---

## 6.3 Menangani Gambar Nyata di Dunia Nyata

Di lingkungan produksi (*production*), seorang engineer wajib menangani **Loading State** dan **Error State**:

```dart
Image.network(
  'https://images.unsplash.com/photo-1542291026-7eec264c27ff',
  fit: BoxFit.cover,
  loadingBuilder: (context, child, loadingProgress) {
    if (loadingProgress == null) return child;
    return const Center(
      child: CircularProgressIndicator(strokeWidth: 2),
    );
  },
  errorBuilder: (context, error, stackTrace) {
    return Container(
      color: const Color(0xFFF1F5F9),
      child: const Center(
        child: Icon(Icons.broken_image_rounded, color: Colors.grey, size: 36),
      ),
    );
  },
)
```

---

## 6.4 Misi Magang 6: Merancang Banner Majalah Tren Teknologi (Editorial Card)

```
 +---------------------------------------------------------------+
 | [ TAG: ARTIFICIAL INTELLIGENCE ]                              |
 |                                                               |
 |                                                               |
 | Masa Depan Antarmuka Generatif: Ketika Piksel Dilukis         |
 | oleh Algoritma Cerdas                                         |
 | (•) Alvin Pratama  •  4 Menit Baca                            |
 +---------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 6.2:</strong> Sketsa Desain Kartu Editorial Berita Teknologi dengan Efek Vignette Overlay Gelap di Atas Gambar.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const EditorialNewsApp());
}

class EditorialNewsApp extends StatelessWidget {
  const EditorialNewsApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Color(0xFF0B0F19),
        body: Center(
          child: Padding(
            padding: EdgeInsets.all(20.0),
            child: FeaturedEditorialCard(),
          ),
        ),
      ),
    );
  }
}

class FeaturedEditorialCard extends StatelessWidget {
  const FeaturedEditorialCard({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      height: 380,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.5),
            blurRadius: 20,
            offset: const Offset(0, 10),
          ),
        ],
      ),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(28),
        child: Stack(
          children: [
            Positioned.fill(
              child: Image.network(
                'https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?q=80&w=800',
                fit: BoxFit.cover,
                errorBuilder: (context, error, stackTrace) => Container(
                  color: const Color(0xFF1E293B),
                  child: const Center(
                    child: Icon(Icons.image_not_supported, color: Colors.white54, size: 40),
                  ),
                ),
              ),
            ),
            Positioned.fill(
              child: Container(
                decoration: BoxDecoration(
                  gradient: LinearGradient(
                    colors: [
                      Colors.transparent,
                      Colors.black.withOpacity(0.3),
                      Colors.black.withOpacity(0.95),
                    ],
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    stops: const [0.3, 0.6, 1.0],
                  ),
                ),
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(24.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                    decoration: BoxDecoration(
                      color: const Color(0xFF6366F1).withOpacity(0.9),
                      borderRadius: BorderRadius.circular(30),
                    ),
                    child: const Text(
                      'ARTIFICIAL INTELLIGENCE',
                      style: TextStyle(
                        color: Colors.white,
                        fontSize: 11,
                        fontWeight: FontWeight.w800,
                        letterSpacing: 1.1,
                      ),
                    ),
                  ),
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Masa Depan Antarmuka Generatif: Ketika Piksel Dilukis oleh Algoritma Cerdas',
                        style: TextStyle(
                          color: Colors.white,
                          fontSize: 22,
                          fontWeight: FontWeight.w800,
                          height: 1.3,
                        ),
                      ),
                      const SizedBox(height: 14),
                      Row(
                        children: [
                          const CircleAvatar(
                            radius: 12,
                            backgroundColor: Color(0xFF818CF8),
                            child: Icon(Icons.person, color: Colors.white, size: 14),
                          ),
                          const SizedBox(width: 8),
                          const Text(
                            'Alvin Pratama',
                            style: TextStyle(
                              color: Colors.white,
                              fontSize: 13,
                              fontWeight: FontWeight.w600,
                            ),
                          ),
                          const SizedBox(width: 12),
                          Container(
                            width: 4,
                            height: 4,
                            decoration: const BoxDecoration(
                              shape: BoxShape.circle,
                              color: Colors.white54,
                            ),
                          ),
                          const SizedBox(width: 12),
                          const Icon(Icons.access_time_rounded, color: Colors.white54, size: 14),
                          const SizedBox(width: 4),
                          const Text(
                            '4 Menit Baca',
                            style: TextStyle(color: Colors.white70, fontSize: 12),
                          ),
                        ],
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 7: MENGHIDUPKAN LAYAR – STATEFULWIDGET & GESTURES

## 7.1 Sketsa Visual: Patung Lilin Museum vs Robot Cerdas Interaktif

Hingga Bab 6, seluruh antarmuka yang kita buat sangat indah, namun mereka seperti lukisan di galeri seni: dipandang mata tapi tidak bereaksi apa-apa saat disentuh. Sekarang saatnya mengubah patung lilin tersebut menjadi robot hidup!

```
     [ STATELESS WIDGET ]                        [ STATEFUL WIDGET ]
     (Patung Lilin Galeri Seni)                  (Robot Interaktif Pintar)
     
     +-----------------------+                   +-----------------------+
     |  DATA: "Suka (0)"     |                   |  DATA: count = 0      |
     |                       |                   |                       |
     |    [ Jari Pengguna ]  |                   |    [ Jari Pengguna ]  |
     |           │           |                   |           │           |
     |           ▼           |                   |           ▼           |
     |     (DIKLIK!)         |                   |     (DIKLIK!)         |
     |           │           |                   |           │           |
     |           ▼           |                   |           ▼           |
     |     DIAM MEMBATU!     |                   |    setState(() {      |
     |  Tidak bisa berubah   |                   |      count++;         |
     |  sampai kiamat.       |                   |    });                |
     |                       |                   |           │           |
     |                       |                   |           ▼           |
     |                       |                   | LAYAR BERKEDIP CEPAT! |
     |                       |                   | DATA: "Suka (1)" ❤️   |
     +-----------------------+                   +-----------------------+
```
<div class="image-caption"><strong>Gambar 7.1:</strong> Perbedaan Siklus Hidup Antara StatelessWidget yang Statis dan Reaktivitas Layar pada StatefulWidget.</div>

---

## 7.2 Analogi: Saklar Lampu, Papan Skor, dan Ritual Sakral `setState()`

Bayangkan kamu sedang menonton pertandingan bulutangkis di gelanggang olahraga. Di pinggir lapangan, ada papan skor digital.

Setiap kali atlet Indonesia melancarkan smes keras dan mencetak angka, wasit menekan sebuah remote kecil di tangannya. Angka `18` di papan skor seketika berubah menjadi `19`. Lampu LED papan skor tidak meledak, seluruh stadion tidak perlu dihancurkan dan dibangun ulang dari nol. **Hanya digit angka skor saja yang menyala ulang dengan nilai baru!**

Di Flutter:
- Angka skor yang tersimpan di dalam memori disebut **`State`** (Kondisi/Data).
- Remote kecil di tangan wasit adalah fungsi **`setState()`**.
- Layar LED yang memperbarui digitnya adalah proses **`Re-build UI`**.

---

## 7.3 Merasakan Sentuhan: `InkWell` vs `GestureDetector`

1. **`GestureDetector`**: Sang detektif serbaguna. Mampu mendeteksi berbagai jenis gestur kompleks: `onTap`, `onDoubleTap`, `onLongPress`, hingga usapan geser (*drag/pan*).
2. **`InkWell`**: Ketika diketuk, muncul efek **riak air (*ripple effect*)** transparan khas Material Design.

---

## 7.4 Misi Magang 7: Membuat Tombol Like Animatif & Penghitung Belanja Interaktif

```
 +-------------------------------------------------------------+
 | [FOTO]  Nasi Goreng Wagyu Keju            [ (❤️) Favorit ]  |
 |         Rp 45.000 / porsi                                   |
 |                                                             |
 |   Jumlah Pesanan:                 Total Harga:              |
 |   [ - ]   2   [ + ]               Rp 90.000                 |
 +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 7.2:</strong> Wireframe Komponen Belanja Interaktif: Tombol Favorit Reaktif dan Counter Kuantitas Pesanan Real-Time.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const InteractiveCartApp());
}

class InteractiveCartApp extends StatelessWidget {
  const InteractiveCartApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(useMaterial3: true),
      home: const Scaffold(
        backgroundColor: Color(0xFFF8FAFC),
        body: Center(
          child: Padding(
            padding: EdgeInsets.all(20.0),
            child: InteractiveFoodCard(),
          ),
        ),
      ),
    );
  }
}

class InteractiveFoodCard extends StatefulWidget {
  const InteractiveFoodCard({super.key});

  @override
  State<InteractiveFoodCard> createState() => _InteractiveFoodCardState();
}

class _InteractiveFoodCardState extends State<InteractiveFoodCard> {
  bool _isLiked = false;
  int _quantity = 1;
  final int _unitPrice = 45000;

  void _toggleLike() {
    setState(() {
      _isLiked = !_isLiked;
    });
  }

  void _increaseQty() {
    setState(() {
      _quantity++;
    });
  }

  void _decreaseQty() {
    if (_quantity > 1) {
      setState(() {
        _quantity--;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final int totalPrice = _quantity * _unitPrice;

    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(24),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.06),
            blurRadius: 18,
            offset: const Offset(0, 8),
          ),
        ],
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Row(
            children: [
              Container(
                width: 65,
                height: 65,
                decoration: BoxDecoration(
                  color: const Color(0xFFFEF3C7),
                  borderRadius: BorderRadius.circular(16),
                ),
                child: const Icon(
                  Icons.ramen_dining_rounded,
                  color: Color(0xFFD97706),
                  size: 38,
                ),
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Nasi Goreng Wagyu',
                      style: TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w800,
                        color: Color(0xFF0F172A),
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      'Rp $_unitPrice / porsi',
                      style: const TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w600,
                        color: Color(0xFF64748B),
                      ),
                    ),
                  ],
                ),
              ),
              Material(
                color: _isLiked ? const Color(0xFFFFE4E6) : const Color(0xFFF1F5F9),
                shape: const CircleBorder(),
                child: InkWell(
                  customBorder: const CircleBorder(),
                  onTap: _toggleLike,
                  child: Padding(
                    padding: const EdgeInsets.all(10.0),
                    child: Icon(
                      _isLiked ? Icons.favorite_rounded : Icons.favorite_border_rounded,
                      color: _isLiked ? const Color(0xFFE11D48) : const Color(0xFF94A3B8),
                      size: 24,
                    ),
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 20),
          const Divider(color: Color(0xFFF1F5F9), thickness: 1.5),
          const SizedBox(height: 16),
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
                decoration: BoxDecoration(
                  color: const Color(0xFFF8FAFC),
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: const Color(0xFFE2E8F0)),
                ),
                child: Row(
                  children: [
                    IconButton(
                      icon: const Icon(Icons.remove, size: 18),
                      color: _quantity > 1 ? const Color(0xFF0F172A) : const Color(0xFFCBD5E1),
                      onPressed: _quantity > 1 ? _decreaseQty : null,
                      constraints: const BoxConstraints(minWidth: 32, minHeight: 32),
                      padding: EdgeInsets.zero,
                    ),
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 12),
                      child: Text(
                        '$_quantity',
                        style: const TextStyle(
                          fontSize: 16,
                          fontWeight: FontWeight.w800,
                          color: Color(0xFF0F172A),
                        ),
                      ),
                    ),
                    IconButton(
                      icon: const Icon(Icons.add, size: 18),
                      color: const Color(0xFF0F172A),
                      onPressed: _increaseQty,
                      constraints: const BoxConstraints(minWidth: 32, minHeight: 32),
                      padding: EdgeInsets.zero,
                    ),
                  ],
                ),
              ),
              Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  const Text(
                    'TOTAL PEMBAYARAN',
                    style: TextStyle(
                      fontSize: 10,
                      fontWeight: FontWeight.w700,
                      color: Color(0xFF94A3B8),
                      letterSpacing: 0.8,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    'Rp $totalPrice',
                    style: const TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.w900,
                      color: Color(0xFF02569B),
                    ),
                  ),
                ],
              ),
            ],
          ),
        ],
      ),
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 8: PINTU GERBANG INFORMASI – FORMULIR & VALIDASI ELEGAN

## 8.1 Sketsa Visual: Petugas Resepsionis Hotel Bintang Lima

Formulir adalah tempat bertemunya manusia dengan mesin. Jika resepsionis hotel bersikap kasar dan membingungkan, tamu akan segera berbalik arah dan pergi:

```
        +-------------------------------------------------------+
        |                 ANATOMI INPUT MODERN                  |
        |                                                       |
        |  Email Kantor                                         |
        |  +-------------------------------------------------+  |
        |  | (Ikon Surat) | alvin@perusahaan.com |  (Silang) |  |
        |  +-------------------------------------------------+  |
        |  [v] Format email sudah valid dan siap didaftarkan    |
        |                                                       |
        |  Kata Sandi Rahasia                                   |
        |  +-------------------------------------------------+  |
        |  | (Ikon Gembok) | •••••••••••••••••• | (Mata Intip)|  |
        |  +-------------------------------------------------+  |
        |  [!] Kata sandi minimal harus 8 karakter kombinasi!   |
        +-------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 8.1:</strong> Anatomi Struktur Formulir Input Elegan dengan Ikon Pendukung dan Validasi Real-Time.</div>

---

## 8.2 Mengontrol Teks: `TextEditingController` & `FocusNode`

Jawabannya adalah **`TextEditingController`**:
- Mengambil teks: `controller.text`
- Menghapus: `controller.clear()`

> [!WARNING]
> **Kebocoran Memori (Memory Leak Alert!)**:  
> Wajib memanggil `controller.dispose()` di dalam metode `dispose()` StatefulWidget!

---

## 8.3 Misi Magang 8: Halaman Masuk & Pendaftaran Akun Modern

```
 +-------------------------------------------------------------+
 | [KUNCI] Masuk ke Akun                                       |
 |         Gunakan email internal magang.                      |
 |                                                             |
 | Alamat Email                                                |
 | [ ✉ | nama@perusahaan.com                                 ] |
 |                                                             |
 | Kata Sandi Rahasia                                          |
 | [ 🔒 | ••••••••••••••••••                           (👁)  ] |
 |                                                             |
 | [              TOMBOL: MASUK SEKARANG                     ] |
 +-------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 8.2:</strong> Sketsa Wireframe Halaman Masuk Akun dengan Validasi Lengkap dan Fitur Intip Kata Sandi.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const LoginScreenApp());
}

class LoginScreenApp extends StatelessWidget {
  const LoginScreenApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF02569B),
      ),
      home: const ModernLoginScreen(),
    );
  }
}

class ModernLoginScreen extends StatefulWidget {
  const ModernLoginScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(28.0),
            child: Form(
              key: _formKey,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    width: 52,
                    height: 52,
                    decoration: BoxDecoration(
                      color: const Color(0xFFE0F2FE),
                      borderRadius: BorderRadius.circular(14),
                    ),
                    child: const Icon(Icons.lock_open_rounded, color: Color(0xFF02569B), size: 28),
                  ),
                  const SizedBox(height: 20),
                  const Text(
                    'Masuk ke Akun',
                    style: TextStyle(
                      fontSize: 28,
                      fontWeight: FontWeight.w900,
                      color: Color(0xFF0F172A),
                    ),
                  ),
                  const SizedBox(height: 6),
                  const Text(
                    'Gunakan email internal magang untuk mengakses repositori.',
                    style: TextStyle(fontSize: 14, color: Color(0xFF64748B)),
                  ),
                  const SizedBox(height: 32),
                  const Text(
                    'Alamat Email',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: Color(0xFF334155)),
                  ),
                  const SizedBox(height: 8),
                  TextFormField(
                    controller: _emailController,
                    keyboardType: TextInputType.emailAddress,
                    decoration: InputDecoration(
                      hintText: 'nama@perusahaan.com',
                      prefixIcon: const Icon(Icons.mail_outline_rounded, color: Color(0xFF94A3B8)),
                      filled: true,
                      fillColor: const Color(0xFFF8FAFC),
                      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFFE2E8F0)),
                      ),
                      enabledBorder: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFFE2E8F0)),
                      ),
                      focusedBorder: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFF02569B), width: 2),
                      ),
                    ),
                    validator: (value) {
                      if (value == null || value.trim().isEmpty) {
                        return 'Email wajib diisi!';
                      }
                      if (!value.contains('@') || !value.contains('.')) {
                        return 'Format email tidak valid (contoh: user@gmail.com)';
                      }
                      return null;
                    },
                  ),
                  const SizedBox(height: 20),
                  const Text(
                    'Kata Sandi Rahasia',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: Color(0xFF334155)),
                  ),
                  const SizedBox(height: 8),
                  TextFormField(
                    controller: _passwordController,
                    obscureText: _obscurePassword,
                    decoration: InputDecoration(
                      hintText: 'Minimal 6 karakter',
                      prefixIcon: const Icon(Icons.key_rounded, color: Color(0xFF94A3B8)),
                      suffixIcon: IconButton(
                        icon: Icon(
                          _obscurePassword ? Icons.visibility_off_rounded : Icons.visibility_rounded,
                          color: const Color(0xFF94A3B8),
                        ),
                        onPressed: () {
                          setState(() {
                            _obscurePassword = !_obscurePassword;
                          });
                        },
                      ),
                      filled: true,
                      fillColor: const Color(0xFFF8FAFC),
                      contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                      border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFFE2E8F0)),
                      ),
                      enabledBorder: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFFE2E8F0)),
                      ),
                      focusedBorder: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: const BorderSide(color: Color(0xFF02569B), width: 2),
                      ),
                    ),
                    validator: (value) {
                      if (value == null || value.isEmpty) {
                        return 'Kata sandi wajib diisi!';
                      }
                      if (value.length < 6) {
                        return 'Kata sandi minimal 6 karakter!';
                      }
                      return null;
                    },
                  ),
                  const SizedBox(height: 30),
                  SizedBox(
                    width: double.infinity,
                    height: 52,
                    child: ElevatedButton(
                      onPressed: _submitLogin,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: const Color(0xFF02569B),
                        foregroundColor: Colors.white,
                        elevation: 0,
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(14),
                        ),
                      ),
                      child: const Text(
                        'Masuk Sekarang',
                        style: TextStyle(fontSize: 16, fontWeight: FontWeight.w700),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _obscurePassword = true;

  @override
  void dispose() {
    _emailController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  void _submitLogin() {
    if (_formKey.currentState!.validate()) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          backgroundColor: const Color(0xFF10B981),
          behavior: SnackBarBehavior.floating,
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
          content: Row(
            children: [
              const Icon(Icons.check_circle_rounded, color: Colors.white),
              const SizedBox(width: 10),
              Text('Selamat datang kembali, ${_emailController.text}!'),
            ],
          ),
        ),
      );
    }
  }
}
```

<div class="page-break"></div>

---

# BAB 9: SATU KODE SEMUA LAYAR – LAYOUT RESPONSIF & ADAPTIF

## 9.1 Sketsa Visual: Filosofi Air Bruce Lee Menemui Segala Wadah

Di dunia aplikasi mobile, layout aplikasimu harus bertindak persis seperti air:

```
    [ LAYAR SMARTPHONE KECIL (360 dp) ]        [ LAYAR TABLET / IPAD LEBAR (800 dp) ]
     (Tata Letak 1 Kolom Vertikal)              (Tata Letak 2 Kolom Berdampingan)

     +-------------------------------+          +-----------------------------------+
     | [HEADER] Ringkasan Finansial  |          | [KOLOM KIRI]    | [KOLOM KANAN]   |
     +-------------------------------+          |                 |                 |
     | [KARTU 1] Pemasukan Bulan Ini |          | [KARTU 1]       | [GRAFIK TREN]   |
     +-------------------------------+          | Pemasukan       | Pertumbuhan     |
     | [KARTU 2] Pengeluaran         |          |                 | Mingguan        |
     +-------------------------------+          | [KARTU 2]       |                 |
     | [GRAFIK TREN]                 |          | Pengeluaran     |                 |
     +-------------------------------+          +-----------------------------------+
```
<div class="image-caption"><strong>Gambar 9.1:</strong> Visualisasi Adaptasi Antarmuka Pengguna: Satu Kolom pada Smartphone Berubah Menjadi Dua Kolom Seimbang pada Layar Tablet.</div>

---

## 9.2 Mengukur Layar dengan `MediaQuery` vs Menghormati Batasan dengan `LayoutBuilder`

- **`MediaQuery`**: Mengukur seluruh dimensi layar smartphone (`MediaQuery.of(context).size.width`).
- **`LayoutBuilder`**: Mengukur batasan ruang yang diberikan oleh widget pembungkusnya (*parent constraints*).

---

## 9.3 Mengatasi Baris Berdesakan dengan `Wrap`

```dart
Wrap(
  spacing: 8.0,
  runSpacing: 8.0,
  children: const [
    Chip(label: Text('Flutter')),
    Chip(label: Text('Dart')),
    Chip(label: Text('Front-End Guild')),
    Chip(label: Text('Silicon Valley Standards')),
    Chip(label: Text('Pixel Perfect UI')),
  ],
)
```

---

## 9.4 Misi Magang 9: Dashboard Analitik Multi-Perangkat (HP & Tablet)

```
 [ MODE SMARTPHONE: VERTIKAL ]                 [ MODE TABLET: HORIZONTAL ]
 +---------------------------+                 +-----------------------------------------+
 | Tingkat Crash: 0.01%      |                 | Crash: 0.01% | FPS: 119.4 | TTI: 240 ms |
 | ------------------------- |                 +-----------------------------------------+
 | Frame Rate: 119.4 FPS     |
 | ------------------------- |
 | Waktu Muat: 240 ms        |
 +---------------------------+
```
<div class="image-caption"><strong>Gambar 9.2:</strong> Sketsa Wireframe Komparasi Tata Letak Dashboard Analitik pada Smartphone vs Layar Lebar Tablet.</div>

### Kode Solusi Lengkap:

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const ResponsiveDashboardApp());
}

class ResponsiveDashboardApp extends StatelessWidget {
  const ResponsiveDashboardApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF02569B),
      ),
      home: const ResponsiveDashboardScreen(),
    );
  }
}

class ResponsiveDashboardScreen extends StatelessWidget {
  const ResponsiveDashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final double screenWidth = MediaQuery.of(context).size.width;
    final bool isTablet = screenWidth >= 600;

    return Scaffold(
      backgroundColor: const Color(0xFFF8FAFC),
      appBar: AppBar(
        title: Text(
          isTablet ? 'Engineering Dashboard (Mode Tablet)' : 'Dashboard (Mode HP)',
          style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 18),
        ),
        backgroundColor: Colors.white,
        elevation: 0,
        actions: [
          Container(
            margin: const EdgeInsets.only(right: 16),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
            decoration: BoxDecoration(
              color: isTablet ? const Color(0xFFDCFCE7) : const Color(0xFFE0F2FE),
              borderRadius: BorderRadius.circular(20),
            ),
            child: Row(
              children: [
                Icon(
                  isTablet ? Icons.tablet_mac_rounded : Icons.smartphone_rounded,
                  size: 16,
                  color: isTablet ? const Color(0xFF15803D) : const Color(0xFF0369A1),
                ),
                const SizedBox(width: 6),
                Text(
                  '${screenWidth.toInt()} dp',
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.bold,
                    color: isTablet ? const Color(0xFF15803D) : const Color(0xFF0369A1),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: EdgeInsets.all(isTablet ? 24.0 : 16.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'Ringkasan Kinerja Sprint',
                style: TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.w800,
                  color: Color(0xFF0F172A),
                ),
              ),
              const SizedBox(height: 6),
              const Text(
                'Data telemetri antarmuka pengguna dalam 30 hari terakhir.',
                style: TextStyle(fontSize: 13, color: Color(0xFF64748B)),
              ),
              const SizedBox(height: 20),
              if (isTablet)
                const Row(
                  children: [
                    Expanded(
                      child: StatCard(
                        title: 'Tingkat Crash',
                        value: '0.01%',
                        subtitle: '-0.04% vs minggu lalu',
                        icon: Icons.shield_rounded,
                        accentColor: Color(0xFF10B981),
                      ),
                    ),
                    SizedBox(width: 14),
                    Expanded(
                      child: StatCard(
                        title: 'Frame Rate',
                        value: '119.4 FPS',
                        subtitle: 'Super mulus & responsif',
                        icon: Icons.speed_rounded,
                        accentColor: Color(0xFF02569B),
                      ),
                    ),
                    SizedBox(width: 14),
                    Expanded(
                      child: StatCard(
                        title: 'Waktu Muat (TTI)',
                        value: '240 ms',
                        subtitle: 'Optimal di jaringan 4G',
                        icon: Icons.bolt_rounded,
                        accentColor: Color(0xFFF59E0B),
                      ),
                    ),
                  ],
                )
              else
                const Column(
                  children: [
                    StatCard(
                      title: 'Tingkat Crash',
                      value: '0.01%',
                      subtitle: '-0.04% vs minggu lalu',
                      icon: Icons.shield_rounded,
                      accentColor: Color(0xFF10B981),
                    ),
                    SizedBox(height: 12),
                    StatCard(
                      title: 'Frame Rate',
                      value: '119.4 FPS',
                      subtitle: 'Super mulus & responsif',
                      icon: Icons.speed_rounded,
                      accentColor: Color(0xFF02569B),
                    ),
                    SizedBox(height: 12),
                    StatCard(
                      title: 'Waktu Muat (TTI)',
                      value: '240 ms',
                      subtitle: 'Optimal di jaringan 4G',
                      icon: Icons.bolt_rounded,
                      accentColor: Color(0xFFF59E0B),
                    ),
                  ],
                ),
              const SizedBox(height: 28),
              const Text(
                'Guild Focus Topics',
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w700,
                  color: Color(0xFF0F172A),
                ),
              ),
              const SizedBox(height: 12),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  _buildTag('Adaptive Layout'),
                  _buildTag('Impeller Engine'),
                  _buildTag('Micro Animations'),
                  _buildTag('Material 3'),
                  _buildTag('Zero Memory Leak'),
                  _buildTag('Silicon Valley Grade'),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  static Widget _buildTag(String text) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: const Color(0xFFE2E8F0)),
      ),
      child: Text(
        text,
        style: const TextStyle(
          fontSize: 12,
          fontWeight: FontWeight.w600,
          color: Color(0xFF475569),
        ),
      ),
    );
  }
}

class StatCard extends StatelessWidget {
  final String title;
  final String value;
  final String subtitle;
  final IconData icon;
  final Color accentColor;

  const StatCard({
    super.key,
    required this.title,
    required this.value,
    required this.subtitle,
    required this.icon,
    required this.accentColor,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: const Color(0xFFE2E8F0)),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.02),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                title,
                style: const TextStyle(
                  fontSize: 13,
                  fontWeight: FontWeight.w600,
                  color: Color(0xFF64748B),
                ),
              ),
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: accentColor.withOpacity(0.12),
                  borderRadius: BorderRadius.circular(10),
                ),
                child: Icon(icon, color: accentColor, size: 20),
              ),
            ],
          ),
          const SizedBox(height: 14),
          Text(
            value,
            style: const TextStyle(
              fontSize: 24,
              fontWeight: FontWeight.w900,
              color: Color(0xFF0F172A),
            ),
          ),
          const SizedBox(height: 6),
          Text(
            subtitle,
            style: TextStyle(
              fontSize: 11,
              fontWeight: FontWeight.w500,
              color: accentColor,
            ),
          ),
        ],
      ),
    );
  }
}
```

<div class="page-break"></div>

---

# BAB 10: KARYA AKHIR – ANIMASI MIKRO & PROYEK CAPSTONE

## 10.1 Sketsa Visual: Bumbu Rahasia Chef & Ilusi Pesulap

Di dunia aplikasi mobile, bumbu rahasia tersebut adalah **Micro-Animations & Seamless Transitions**:

```
 [ HALAMAN 1: DAFTAR MAKANAN ]                  [ HALAMAN 2: DETAIL MAKANAN ]

  +---------------------------+                  +---------------------------+
  |                           |                  | [=======================] |
  |  [FOTO BURGER KECIL]      |                  | [   FOTO BURGER BESAR   ] |
  |  (Ukuran: 80x80)          |                  | [  (TERBANG MEMBESAR)   ] |
  |  Wagyu Deluxe Burger      |                  | [                       ] |
  |                           |                  | [=======================] |
  |  Tag: 'burger-hero-1'     |                  |                           |
  |                           |                  |  Wagyu Deluxe Burger      |
  |      [ KETUK ITEM ]       |                  |  Deskripsi lengkap bahan, |
  |            │              |                  |  kalori, dan resep chef.  |
  +────────────┼──────────────+                  +───────────────────────────+
               │                                               ▲
               └────────── WIDGET HERO ANIMATION ──────────────┘
                    Foto "terbang" mulus melintasi layar!
```
<div class="image-caption"><strong>Gambar 10.1:</strong> Mekanisme Transisi Visual Gambar Terbang Melintasi Layar Menggunakan Hero Widget Tanpa Rumus Fisika Rumit.</div>

---

## 10.2 Animasi Mulus Tanpa Pusing: `AnimatedContainer` & `Hero`

- **`AnimatedContainer`**: Mengubah ukuran, warna, atau radius secara halus otomatis.
- **`Hero Widget`**: Menghubungkan dua elemen gambar di dua layar berbeda dengan tag kembar.

---

## 10.3 Capstone Project: Membangun Aplikasi "BiteGo Gourmet Delivery"

```
 +---------------------------------------------------------------+
 |  ARSITEKTUR ANTARMUKA LENGKAP APLIKASI BITEGO GOURMET         |
 |                                                               |
 |  [ Beranda ]                                                  |
 |  ├── Lokasi Pengantaran & Notifikasi                          |
 |  ├── Carousel Banner Voucher Diskon Magang                    |
 |  ├── Kategori Pilihan (Burger, Pizza, Ramen, Minuman)         |
 |  └── Daftar Menu Favorit (Hero Origin)                        |
 |                                                               |
 |        │ (Ketuk Item Menu)                                    |
 |        ▼                                                      |
 |  [ Detail Screen ]                                            |
 |  ├── Gambar Bundar Terbang (Hero Destination)                 |
 |  ├── Rating, Estimasi Waktu Memasak, & Deskripsi Chef         |
 |  └── Sticky Bottom Bar (Counter Porsi & Tombol Pesan Dinamis) |
 +---------------------------------------------------------------+
```
<div class="image-caption"><strong>Gambar 10.2:</strong> Arsitektur Antarmuka dan Alur Pengguna (User Flow) Aplikasi Capstone BiteGo Gourmet Delivery.</div>

### Kode Lengkap Capstone Project (Bisa Langsung Dijalankan):

```dart
import 'package:flutter/material.dart';

void main() {
  runApp(const BiteGoApp());
}

class FoodItem {
  final String id;
  final String name;
  final String category;
  final int price;
  final double rating;
  final int reviews;
  final String cookingTime;
  final String description;
  final IconData iconData;
  final Color badgeColor;

  const FoodItem({
    required this.id,
    required this.name,
    required this.category,
    required this.price,
    required this.rating,
    required this.reviews,
    required this.cookingTime,
    required this.description,
    required this.iconData,
    required this.badgeColor,
  });
}

final List<FoodItem> mockFoodList = [
  const FoodItem(
    id: 'food_1',
    name: 'Truffle Wagyu Burger Deluxe',
    category: 'Gourmet Burger',
    price: 78000,
    rating: 4.9,
    reviews: 320,
    cookingTime: '15-20 min',
    description:
        'Daging sapi Wagyu Australia pilihan dipanggang sempurna dengan lelehan keju Cheddar tua, minyak jamur truffle hitam murni, dan roti brioche panggang mentega lembut.',
    iconData: Icons.lunch_dining_rounded,
    badgeColor: Color(0xFFE11D48),
  ),
  const FoodItem(
    id: 'food_2',
    name: 'Margherita Pizza Napoletana',
    category: 'Artisan Pizza',
    price: 95000,
    rating: 4.8,
    reviews: 185,
    cookingTime: '20-25 min',
    description:
        'Adonan fermentasi alami 48 jam dengan saus tomat San Marzano Italia, keju Mozzarella Fior di Latte segar, daun kemangi aromatik, dan tetesan extra virgin olive oil.',
    iconData: Icons.local_pizza_rounded,
    badgeColor: Color(0xFFF59E0B),
  ),
  const FoodItem(
    id: 'food_3',
    name: 'Tonkotsu Ramen Chashu Spesial',
    category: 'Japanese Noodle',
    price: 65000,
    rating: 4.9,
    reviews: 410,
    cookingTime: '12-15 min',
    description:
        'Kuah kaldu kolagen gurih yang dimasak perlahan selama 16 jam, mie buatan tangan kenyal, telur ajitsuke tamago setengah matang, dan irisan daging chashu panggang lembut.',
    iconData: Icons.ramen_dining_rounded,
    badgeColor: Color(0xFF0284C7),
  ),
];

class BiteGoApp extends StatelessWidget {
  const BiteGoApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'BiteGo Gourmet Delivery',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        fontFamily: 'sans-serif',
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFFE11D48),
          primary: const Color(0xFFE11D48),
        ),
        scaffoldBackgroundColor: const Color(0xFFF8FAFC),
      ),
      home: const HomeScreen(),
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _selectedCategoryIndex = 0;
  final List<String> _categories = ['Semua Menu', 'Burger', 'Pizza', 'Ramen', 'Minuman'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
        centerTitle: false,
        title: const Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Icon(Icons.location_on_rounded, size: 16, color: Color(0xFFE11D48)),
                SizedBox(width: 4),
                Text(
                  'Antar ke Kantor Pusat',
                  style: TextStyle(fontSize: 12, color: Color(0xFF64748B), fontWeight: FontWeight.w600),
                ),
              ],
            ),
            SizedBox(height: 2),
            Text(
              'Menara Tech Valley, Lt. 18 🏢',
              style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: Color(0xFF0F172A)),
            ),
          ],
        ),
        actions: [
          Container(
            margin: const EdgeInsets.only(right: 16),
            decoration: BoxDecoration(
              color: Colors.white,
              shape: BoxShape.circle,
              boxShadow: [
                BoxShadow(color: Colors.black.withOpacity(0.05), blurRadius: 10, offset: const Offset(0, 3)),
              ],
            ),
            child: IconButton(
              icon: const Icon(Icons.notifications_none_rounded, color: Color(0xFF0F172A)),
              onPressed: () {},
            ),
          ),
        ],
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.symmetric(vertical: 12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20),
                child: Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(22),
                  decoration: BoxDecoration(
                    gradient: const LinearGradient(
                      colors: [Color(0xFFE11D48), Color(0xFFBE123C), Color(0xFF881337)],
                      begin: Alignment.topLeft,
                      end: Alignment.bottomRight,
                    ),
                    borderRadius: BorderRadius.circular(24),
                    boxShadow: [
                      BoxShadow(
                        color: const Color(0xFFE11D48).withOpacity(0.35),
                        blurRadius: 18,
                        offset: const Offset(0, 8),
                      ),
                    ],
                  ),
                  child: Row(
                    children: [
                      const Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              'VOUCHER MAGANG PERDANA',
                              style: TextStyle(
                                color: Color(0xFFFECDD3),
                                fontSize: 11,
                                fontWeight: FontWeight.bold,
                                letterSpacing: 1.1,
                              ),
                            ),
                            SizedBox(height: 8),
                            Text(
                              'Gratis Ongkir & Diskon 50%',
                              style: TextStyle(
                                color: Colors.white,
                                fontSize: 19,
                                fontWeight: FontWeight.w900,
                                height: 1.25,
                              ),
                            ),
                            SizedBox(height: 6),
                            Text(
                              'Kode Promo: INTERNHEMAT',
                              style: TextStyle(color: Colors.white70, fontSize: 12),
                            ),
                          ],
                        ),
                      ),
                      Container(
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          color: Colors.white.withOpacity(0.18),
                          shape: BoxShape.circle,
                        ),
                        child: const Icon(Icons.stars_rounded, color: Colors.white, size: 36),
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 24),
              SizedBox(
                height: 40,
                child: ListView.builder(
                  scrollDirection: Axis.horizontal,
                  padding: const EdgeInsets.symmetric(horizontal: 20),
                  itemCount: _categories.length,
                  itemBuilder: (context, index) {
                    final isSelected = _selectedCategoryIndex == index;
                    return GestureDetector(
                      onTap: () {
                        setState(() {
                          _selectedCategoryIndex = index;
                        });
                      },
                      child: Container(
                        margin: const EdgeInsets.only(right: 10),
                        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 8),
                        decoration: BoxDecoration(
                          color: isSelected ? const Color(0xFFE11D48) : Colors.white,
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(
                            color: isSelected ? const Color(0xFFE11D48) : const Color(0xFFE2E8F0),
                          ),
                          boxShadow: isSelected
                              ? [
                                  BoxShadow(
                                    color: const Color(0xFFE11D48).withOpacity(0.25),
                                    blurRadius: 8,
                                    offset: const Offset(0, 3),
                                  ),
                                ]
                              : null,
                        ),
                        child: Center(
                          child: Text(
                            _categories[index],
                            style: TextStyle(
                              color: isSelected ? Colors.white : const Color(0xFF64748B),
                              fontWeight: FontWeight.w700,
                              fontSize: 13,
                            ),
                          ),
                        ),
                      ),
                    );
                  },
                ),
              ),
              const SizedBox(height: 24),
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    const Text(
                      'Pilihan Menu Terlaris',
                      style: TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: Color(0xFF0F172A)),
                    ),
                    TextButton(
                      onPressed: () {},
                      child: const Text('Lihat Semua', style: TextStyle(fontWeight: FontWeight.bold)),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 8),
              ListView.separated(
                physics: const NeverScrollableScrollPhysics(),
                shrinkWrap: true,
                padding: const EdgeInsets.symmetric(horizontal: 20),
                itemCount: mockFoodList.length,
                separatorBuilder: (context, index) => const SizedBox(height: 16),
                itemBuilder: (context, index) {
                  final food = mockFoodList[index];
                  return FoodCardTile(
                    food: food,
                    onTap: () {
                      Navigator.push(
                        context,
                        MaterialPageRoute(
                          builder: (context) => FoodDetailScreen(food: food),
                        ),
                      );
                    },
                  );
                },
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class FoodCardTile extends StatelessWidget {
  final FoodItem food;
  final VoidCallback onTap;

  const FoodCardTile({super.key, required this.food, required this.onTap});

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: Colors.white,
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: const Color(0xFFF1F5F9)),
          boxShadow: [
            BoxShadow(
              color: Colors.black.withOpacity(0.03),
              blurRadius: 12,
              offset: const Offset(0, 4),
            ),
          ],
        ),
        child: Row(
          children: [
            Hero(
              tag: food.id,
              child: Container(
                width: 90,
                height: 90,
                decoration: BoxDecoration(
                  color: food.badgeColor.withOpacity(0.12),
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Center(
                  child: Icon(food.iconData, color: food.badgeColor, size: 48),
                ),
              ),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    food.category.toUpperCase(),
                    style: TextStyle(
                      fontSize: 10,
                      fontWeight: FontWeight.w800,
                      color: food.badgeColor,
                      letterSpacing: 0.8,
                    ),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    food.name,
                    style: const TextStyle(
                      fontSize: 16,
                      fontWeight: FontWeight.bold,
                      color: Color(0xFF0F172A),
                    ),
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                  ),
                  const SizedBox(height: 6),
                  Row(
                    children: [
                      const Icon(Icons.star_rounded, size: 16, color: Color(0xFFF59E0B)),
                      const SizedBox(width: 4),
                      Text(
                        '${food.rating} (${food.reviews})',
                        style: const TextStyle(fontSize: 12, color: Color(0xFF64748B), fontWeight: FontWeight.w500),
                      ),
                      const SizedBox(width: 12),
                      const Icon(Icons.access_time_rounded, size: 14, color: Color(0xFF94A3B8)),
                      const SizedBox(width: 4),
                      Text(
                        food.cookingTime,
                        style: const TextStyle(fontSize: 12, color: Color(0xFF64748B)),
                      ),
                    ],
                  ),
                  const SizedBox(height: 8),
                  Text(
                    'Rp ${food.price}',
                    style: const TextStyle(
                      fontSize: 16,
                      fontWeight: FontWeight.w900,
                      color: Color(0xFF0F172A),
                    ),
                  ),
                ],
              ),
            ),
            const Icon(Icons.arrow_forward_ios_rounded, size: 16, color: Color(0xFFCBD5E1)),
          ],
        ),
      ),
    );
  }
}

class FoodDetailScreen extends StatefulWidget {
  final FoodItem food;

  const FoodDetailScreen({super.key, required this.food});

  @override
  State<FoodDetailScreen> createState() => _FoodDetailScreenState();
}

class _FoodDetailScreenState extends State<FoodDetailScreen> {
  int _orderQuantity = 1;
  bool _isBookmarked = false;

  @override
  Widget build(BuildContext context) {
    final food = widget.food;
    final int totalBill = _orderQuantity * food.price;

    return Scaffold(
      backgroundColor: Colors.white,
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
        leading: IconButton(
          icon: const Icon(Icons.arrow_back_ios_new_rounded, color: Color(0xFF0F172A)),
          onPressed: () => Navigator.pop(context),
        ),
        actions: [
          IconButton(
            icon: Icon(
              _isBookmarked ? Icons.bookmark_rounded : Icons.bookmark_border_rounded,
              color: _isBookmarked ? const Color(0xFFE11D48) : const Color(0xFF0F172A),
            ),
            onPressed: () {
              setState(() {
                _isBookmarked = !_isBookmarked;
              });
            },
          ),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            Expanded(
              child: SingleChildScrollView(
                padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 8),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Center(
                      child: Hero(
                        tag: food.id,
                        child: Container(
                          width: 220,
                          height: 220,
                          decoration: BoxDecoration(
                            color: food.badgeColor.withOpacity(0.12),
                            shape: BoxShape.circle,
                          ),
                          child: Center(
                            child: Icon(food.iconData, color: food.badgeColor, size: 120),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(height: 28),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                          decoration: BoxDecoration(
                            color: food.badgeColor.withOpacity(0.12),
                            borderRadius: BorderRadius.circular(10),
                          ),
                          child: Text(
                            food.category,
                            style: TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.w800,
                              color: food.badgeColor,
                            ),
                          ),
                        ),
                        Row(
                          children: [
                            const Icon(Icons.star_rounded, color: Color(0xFFF59E0B), size: 20),
                            const SizedBox(width: 4),
                            Text(
                              '${food.rating} (${food.reviews} Ulasan)',
                              style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 13),
                            ),
                          ],
                        ),
                      ],
                    ),
                    const SizedBox(height: 14),
                    Text(
                      food.name,
                      style: const TextStyle(
                        fontSize: 24,
                        fontWeight: FontWeight.w900,
                        color: Color(0xFF0F172A),
                        height: 1.25,
                      ),
                    ),
                    const SizedBox(height: 16),
                    const Text(
                      'Deskripsi Racikan Chef:',
                      style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: Color(0xFF0F172A)),
                    ),
                    const SizedBox(height: 8),
                    Text(
                      food.description,
                      style: const TextStyle(
                        fontSize: 14,
                        color: Color(0xFF64748B),
                        height: 1.6,
                      ),
                    ),
                  ],
                ),
              ),
            ),
            Container(
              padding: const EdgeInsets.all(24),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: const BorderRadius.vertical(top: Radius.circular(28)),
                boxShadow: [
                  BoxShadow(
                    color: Colors.black.withOpacity(0.06),
                    blurRadius: 20,
                    offset: const Offset(0, -6),
                  ),
                ],
              ),
              child: Row(
                children: [
                  Container(
                    decoration: BoxDecoration(
                      color: const Color(0xFFF8FAFC),
                      borderRadius: BorderRadius.circular(16),
                      border: Border.all(color: const Color(0xFFE2E8F0)),
                    ),
                    child: Row(
                      children: [
                        IconButton(
                          icon: const Icon(Icons.remove, size: 18),
                          onPressed: _orderQuantity > 1
                              ? () => setState(() => _orderQuantity--)
                              : null,
                        ),
                        Text(
                          '$_orderQuantity',
                          style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800),
                        ),
                        IconButton(
                          icon: const Icon(Icons.add, size: 18),
                          onPressed: () => setState(() => _orderQuantity++),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(width: 16),
                  Expanded(
                    child: SizedBox(
                      height: 52,
                      child: ElevatedButton(
                        onPressed: () {
                          ScaffoldMessenger.of(context).showSnackBar(
                            SnackBar(
                              backgroundColor: const Color(0xFF0F172A),
                              behavior: SnackBarBehavior.floating,
                              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                              content: Text('$_orderQuantity porsi "${food.name}" masuk keranjang!'),
                            ),
                          );
                        },
                        style: ElevatedButton.styleFrom(
                          backgroundColor: const Color(0xFFE11D48),
                          foregroundColor: Colors.white,
                          elevation: 0,
                          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                        ),
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            const Text(
                              'Pesan • ',
                              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                            ),
                            Text(
                              'Rp $totalBill',
                              style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w900),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

<div class="page-break"></div>

---

## 10.4 Panduan Mengonversi Dokumen Ini Menjadi File PDF Siap Cetak

Dokumen markdown ini telah dirancang secara khusus dengan tag pemisah halaman resmi cetak:  
`<div class="page-break"></div>` dan stylesheet CSS media cetak di baris paling atas.

Untuk mengubah dokumen ini menjadi format **PDF Berkualitas Percetakan (High-Resolution E-Book)**, kamu memiliki 3 opsi mudah:

### Opsi A: Menggunakan VS Code Extension (Paling Direkomendasikan)
1. Buka folder proyek ini di **Visual Studio Code**.
2. Masuk ke menu Extensions (`Ctrl + Shift + X` di Windows/Linux atau `Cmd + Shift + X` di Mac).
3. Cari ekstensi bernama **"Markdown PDF"** (oleh yzane) lalu klik **Install**.
4. Buka file `BUKU_PANDUAN_FLUTTER_FRONTEND.md`.
5. Klik kanan di mana saja di dalam editor teks markdown, lalu pilih menu:  
   👉 **Markdown PDF: Export (pdf)**.
6. File PDF berpenampilan buku profesional akan otomatis tercipta di folder yang sama dalam beberapa detik!

### Opsi B: Menggunakan Google Chrome / Edge Browser
1. Buka preview Markdown di VS Code (`Ctrl + Shift + V`).
2. Klik kanan ──► *Print* (atau buka dokumen HTML hasil render markdown di browser).
3. Pada dialog cetak:
   - Destination: **Save as PDF**
   - Paper size: **A4**
   - Margins: **Default** atau **Minimum**
   - Options: Centang opsi **Background graphics** (wajib agar warna box, badge, dan gradien tercetak sempurna!).
4. Klik **Save**.

### Opsi C: Menggunakan Pandoc (Command Line Power User)
Jika kamu memiliki alat `pandoc` dan mesin LaTeX terinstal di komputermu, jalankan perintah terminal berikut:
```bash
pandoc BUKU_PANDUAN_FLUTTER_FRONTEND.md -o Buku_Panduan_Flutter_Frontend.pdf \
  --pdf-engine=wkhtmltopdf \
  --metadata title="Seni Menata Layout Flutter"
```

<div class="page-break"></div>

---

# EPILOG: PESAN TERAKHIR DARI LEAD ENGINEER

*Anak magang yang hebat,*

Jika kamu membaca halaman ini, itu artinya kamu telah menyelesaikan perjalanan panjang yang menakjubkan. Kamu telah melangkah dari seseorang yang belum mengenal arti kata "Widget" hingga berhasil merakit aplikasi kuliner interaktif tingkat industri dengan animasi mikro yang mempesona.

Dunia rekayasa perangkat lunak (*software engineering*) bergerak sangat cepat. Teknologi baru akan terus lahir, perkakas akan terus berganti, dan tren desain akan terus berevolusi. Namun, satu hal yang tidak akan pernah lekang oleh waktu:

> **Kemampuan memecahkan masalah rumit menjadi balok-balok kecil yang teratur, empati pada kenyamanan mata pengguna, dan komitmen menghasilkan kode yang bersih.**

Sebagai mentormu, saya sangat bangga dengan kemajuan belajarmu. Pintu tim engineering selalu terbuka lebar untuk mereka yang berdedikasi dan tidak pernah takut mencoba.

Jaga api rasa ingin tahumu tetap menyala. Teruslah berkarya, teruslah merakit antarmuka yang membanggakan, dan sampai jumpa di panggung teknologi dunia!

Salam hangat,  
**Lead Software Engineer & Engineering Mentor**  
*Front-End Excellence Center*
"""

def main():
    workspace = "/home/dev-alvin/PROJECTS/MOBILE/buku flutter"
    md_path = os.path.join(workspace, "BUKU_PANDUAN_FLUTTER_FRONTEND.md")
    html_path = os.path.join(workspace, "Buku_Panduan_Flutter_Frontend.html")
    pdf_path = os.path.join(workspace, "Buku_Panduan_Flutter_Frontend.pdf")

    print("[1/4] Menuliskan BUKU_PANDUAN_FLUTTER_FRONTEND.md lengkap...")
    content = get_book_markdown()
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"      Tersimpan: {md_path} ({len(content)} karakter)")

    print("[2/4] Mengonversi Markdown ke HTML via marked...")
    cmd_marked = f"npx -y marked --gfm -i '{md_path}' -o '{html_path}'"
    subprocess.run(cmd_marked, shell=True, check=True)

    # Tambahkan pembungkus HTML5 standar dengan meta charset dan print stylesheet
    with open(html_path, "r", encoding="utf-8") as f:
        body_html = f.read()

    full_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Seni Menata Layout Flutter - Panduan Komprehensif Front-End</title>
  <style>
    @page {{
      size: A4;
      margin: 18mm 15mm 18mm 15mm;
    }}
    @media print {{
      body {{
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }}
      .page-break {{
        page-break-after: always !important;
        break-after: page !important;
      }}
      h1 {{
        page-break-before: always !important;
        break-before: page !important;
      }}
      .cover-container {{
        page-break-after: always !important;
        break-after: page !important;
      }}
      pre, table, blockquote, .image-caption {{
        page-break-inside: avoid !important;
        break-inside: avoid !important;
      }}
    }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      line-height: 1.65;
      color: #1E293B;
      background: #FFFFFF;
      max-width: 900px;
      margin: 0 auto;
      padding: 20px;
    }}
    h1, h2, h3, h4 {{
      color: #0F172A;
      font-weight: 800;
    }}
    h1 {{
      font-size: 22pt;
      border-bottom: 2px solid #E2E8F0;
      padding-bottom: 10px;
      margin-top: 30px;
    }}
    h2 {{
      font-size: 15pt;
      margin-top: 25px;
      color: #02569B;
    }}
    h3 {{
      font-size: 12pt;
      margin-top: 20px;
    }}
    pre {{
      background: #0F172A !important;
      color: #F8FAFC !important;
      padding: 16px;
      border-radius: 8px;
      overflow-x: auto;
      font-size: 8.5pt;
      line-height: 1.45;
      border: 1px solid #1E293B;
    }}
    code {{
      font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, Courier, monospace;
      font-size: 0.9em;
    }}
    :not(pre) > code {{
      background: #F1F5F9;
      color: #02569B;
      padding: 2px 6px;
      border-radius: 4px;
      border: 1px solid #E2E8F0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 18px 0;
      font-size: 9.5pt;
    }}
    table, th, td {{
      border: 1px solid #CBD5E1;
    }}
    th {{
      background-color: #F1F5F9;
      color: #0F172A;
      font-weight: 700;
      padding: 9px 12px;
      text-align: left;
    }}
    td {{
      padding: 8px 12px;
    }}
    hr {{
      border: 0;
      height: 1px;
      background: #E2E8F0;
      margin: 30px 0;
    }}
  </style>
</head>
<body>
{body_html}
</body>
</html>
"""
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"      HTML Siap Cetak: {html_path}")

    print("[3/4] Mengonversi HTML ke PDF via Google Chrome Headless...")
    cmd_chrome = (
        f"google-chrome --headless=new --disable-gpu --no-sandbox "
        f"--print-to-pdf='{pdf_path}' '{html_path}'"
    )
    subprocess.run(cmd_chrome, shell=True, check=True)
    pdf_size = os.path.getsize(pdf_path)
    print(f"      PDF Berhasil Dibuat: {pdf_path} ({pdf_size // 1024} KB)")

    print("[4/4] Selesai! Semua dokumen buku dan PDF telah terwujud sempurna.")

if __name__ == "__main__":
    main()

