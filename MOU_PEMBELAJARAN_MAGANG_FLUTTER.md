# MEMORANDUM OF UNDERSTANDING (MoU) & LEARNING AGREEMENT

## PROGRAM MAGANG INTENSIF: FRONT-END MOBILE ENGINEERING DENGAN FLUTTER

**Dokumen Kontrak Pembelajaran & Target Kompetensi Teknis**  
**Nomor Dokumen:** MOU/ENG-INTERN/FLUTTER/2026/001  
**Divisi:** Mobile Engineering Department – Front-End Guild

---

## 1\. PARA PIHAK YANG TERIKAT

Pada hari ini, disepakati perjanjian kemitraan pembimbingan teknis (_Mentorship & Learning Agreement_) antara:

**Nama Mentor / Lead:** Lead Software Engineer & Front-End Guild Master  
**Peran:** Mentor, Evaluator Teknis, dan Penanggung Jawab Kualitas Arsitektur (_Guardian of Code Quality & Engineering Best Practices_).  
\*(Selanjutnya disebut sebagai **"PIHAK PERTAMA"** atau **"MENTOR"**)\*

**Nama Intern:** Software Engineer Intern (Front-End Mobile)  
**Peran:** Pelaksana Magang, Pembelajar Mandiri Aktif, dan Pengembang Antarmuka Aplikasi (_Junior UI Engineer_).  
\*(Selanjutnya disebut sebagai **"PIHAK KEDUA"** atau **"INTERN"**)\*

---

## 2\. LATAR BELAKANG & TUJUAN (OBJECTIVES)

PIHAK KEDUA telah memiliki pemahaman logika dasar pemrograman Dart (percabangan, perulangan, tipe data dasar, dan fungsi), namun belum memiliki pengalaman praktis dalam merancang antarmuka (_User Interface_) menggunakan Flutter.

Program magang ini dirancang secara khusus untuk mentransformasi PIHAK KEDUA dari seorang pemula menjadi **Front-End Flutter Engineer yang siap berkontribusi pada aplikasi level industri (production-ready)** dengan kemampuan:

1.  Mengubah wireframe/desain UI (Figma) menjadi kode Flutter yang _pixel-perfect_.
2.  Memahami hirarki _Widget Tree_ serta mental model deklaratif Flutter.
3.  Menerapkan tata letak (_layouting_) fleksibel, adaptif, dan responsif di berbagai ukuran layar perangkat mobile.
4.  Menghasilkan kode UI yang bersih (_clean code_), modular, dapat digunakan kembali (_reusable_), dan mudah dirawat (_maintainable_).
5.  Menerapkan animasi mikro (_micro-interactions_) dan transisi antarmuka yang mulus (60–120 FPS).

---

## 3\. PETA JALAN PEMBELAJARAN (8-WEEK SPRINT ROADMAP)

Program dirancang dalam 4 Fase Sprint selama 8 Minggu:

```
[FASE 1: MINGGU 1-2] ──► [FASE 2: MINGGU 3-4] ──► [FASE 3: MINGGU 5-6] ──► [FASE 4: MINGGU 7-8]
  Mental Model &           Tata Letak Mahir &        Interaktivitas &          Responsif, Animasi &
  Fondasi Layout            Komponen Estetika         State UI Dasar            Capstone Project
```

### Rincian Target Mingguan (Weekly Deliverables):

| Minggu | Fokus Pembelajaran | Analogi & Konsep Kunci | Target Proyek / Deliverable |
| --- | --- | --- | --- |
| **M1** | Mental Model Deklaratif & Widget Tree | Balok Lego & Kanvas Pelukis (Skia/Impeller) | Merakit "Digital Intern ID Badge" (Kartu Nama Interaktif) |
| **M2** | Anatomi Layar: Scaffold & Tata Letak Dasar (Row & Column) | Rangka Bangunan & Rak Buku Vertikal-Horizontal | Membuat "Modern Coffee Shop Menu Layout" Pixel-Perfect |
| **M3** | Layout Lapis & Multi-Dimensi: Container & Stack-Positioned | Stiker di atas Foto & Lapisan Kue Tart | Membuat "Digital Credit Card & Boarding Pass" dengan Badge Dinamis |
| **M4** | Konten Bergulir & Virtualisasi: ListView & GridView | Gulungan Papirus & Etalase Toko Ritel | Membuat "E-Commerce Product Catalog" (List vertikal + Grid 2 kolom) |
| **M5** | Tipografi, Tema, Material 3, & Manajemen Aset Gambar | Tata Busana & Desain Identitas Brand | Mengonversi Desain Figma "Fashion Editorial App" ke Flutter |
| **M6** | Interaktivitas & Local State Management: StatefulWidget & Input | Saklar Lampu, Papan Skor, & Formulir Bank | Membuat Halaman "Modern Sign-Up & Login" dengan Validasi Real-time |
| **M7** | Layout Responsif & Adaptif: MediaQuery, LayoutBuilder, Wrap | Pakaian All-Size & Air Mengikuti Wadah | Membuat "Dashboard Multi-Device" (Auto-adapt smartphone & tablet) |
| **M8** | Animasi Mikro, Transisi Hero, & Capstone Project Final | Sentuhan Bumbu Chef Bintang Lima | **CAPSTONE:** Aplikasi "BiteGo - Gourmet Food Delivery UI" siap demo |

---

## 4\. DEFINISI SELESAI (DEFINITION OF DONE - DoD)

Setiap kode antarmuka (UI) yang diserahkan oleh INTERN kepada MENTOR harus memenuhi standar mutu berikut sebelum disetujui (_merged_):

1.  **Bebas Garis Kuning-Hitam (**_**Zero Pixel Overflow**_**)**: Tampilan tidak boleh memunculkan _render overflow warning_ pada orientasi portrait maupun layar beresolusi sempit (minimal diuji pada resolusi 360x640 dp hingga 412x915 dp).
2.  **Keterbacaan & Pemecahan Komponen (**_**Component Modularity**_**)**: File antarmuka dilarang menumpuk kode lebih dari 250 baris dalam satu widget tunggal (_no monster widget_). Wajib dipecah menjadi widget kecil yang mandiri (_extracted reusable widgets_).
3.  **Penggunaan Const Constructor**: Seluruh widget statis wajib memakai penanda `const` demi menghemat penggunaan memori dan siklus _re-render_.
4.  **Sentuhan Interaktif Standar**: Setiap elemen yang dapat diklik wajib memiliki respons visual (seperti efek riak `InkWell` atau perubahan opacity).
5.  **Komentar Edukatif**: Kode harus disertai catatan penjelasan singkat mengapa sebuah struktur tata letak (misal: `Expanded` di dalam `Row`) dipilih.

---

## 5\. HAK DAN TANGGUNG JAWAB

### Hak dan Tanggung Jawab MENTOR (Pihak Pertama):

*   Menyediakan materi buku ajar berstandar industri dengan analogi visual yang bersahabat bagi pemula.
*   Melakukan tinjauan kode (_Code Review_) secara konstruktif dan memberikan umpan balik profesional layaknya standar kerja di Silicon Valley / Big Tech.
*   Menyediakan tantangan studi kasus yang realistis sesuai kebutuhan produk komersial.

### Hak dan Tanggung Jawab INTERN (Pihak Kedua):

*   Mempelajari modul materi secara berurutan tanpa melompati bab-bab dasar.
*   Mengerjakan seluruh latihan khusus (_Hands-on Lab_) yang terdapat pada setiap akhir bab.
*   Berani bertanya jika menemukan konsep yang belum dipahami secara tuntas.
*   Mengunggah dan mendokumentasikan hasil kode dalam repositori proyek magang.

---

## 6\. PENUTUP & KOMITMEN

Perjanjian Pembelajaran (_MoU_) ini dibuat dengan itikad baik untuk mendorong akselerasi karier PIHAK KEDUA sebagai Mobile Front-End Engineer yang kompeten, beretika kerja tinggi, dan berdaya saing global.

Disahkan di hadapan Tim Engineering:

_(Ditandatangani secara digital)_

**Lead Software Engineer**  
_(Mentor & Engineering Guild Master)_

**Software Engineer Intern**  
_(Pelaksana Program Magang)_