# -*- coding: utf-8 -*-
"""
Front matter buku: Cover, Sub-cover, Hak Cipta, Kata Pengantar, dan Daftar Isi
"""

def generate_frontmatter():
    return """
  <!-- ==============================================================
       HALAMAN 1: COVER DEPAN RESMI (DARI USER)
       ============================================================== -->
  <div class="cover-page">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/book_cover.jpg" class="cover-image" alt="Sampul Belajar Flutter Dari Nol">
  </div>

  <!-- ==============================================================
       HALAMAN 2: HALAMAN JUDUL & INFORMASI PENERBITAN (RATA TENGAH)
       ============================================================== -->
  <div class="title-page">
    <div>
      <h1>BELAJAR FLUTTER DARI NOL</h1>
      <p class="subtitle">Panduan Membangun Aplikasi Mobile untuk Pemula yang Sudah Mengenal Dart</p>
    </div>

    <div>
      <p class="edition">
        EDISI TERBARU 2026<br>
        Disusun oleh: Alfiansyah
      </p>
    </div>

    <div class="credits">
      <p><strong>Penulis:</strong> Alfiansyah</p>
      <p><strong>Penyunting:</strong> Tim Review Mobile Engineering Guild</p>
      <p><strong>Desainer Sampul:</strong> Tim Desain PERMATA</p>
      <p><strong>Penata Letak:</strong> Mobile Front-End Editorial Guild</p>
    </div>
  </div>

  <!-- ==============================================================
       HALAMAN 3: KETENTUAN HAK CIPTA
       ============================================================== -->
  <div id="hakcipta" class="copyright-page">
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
       HALAMAN 4: KATA PENGANTAR (SESUAI OUTLINE)
       ============================================================== -->
  <div id="katapengantar" class="preface-page">
    <h2>KATA PENGANTAR</h2>
    <p>
      Buku ini ditujukan untuk mahasiswa atau pemula yang sudah memiliki fondasi pemrograman Dart, tetapi belum pernah menggunakan Flutter. Pembaca diharapkan sudah memahami variabel, fungsi, class, dan konsep dasar null safety. Setelah menyelesaikan buku ini, pembaca diharapkan mampu memasang lingkungan pengembangan di Windows maupun Linux, membangun antarmuka aplikasi, mengelola state, mengambil data dari internet, menyimpan data secara lokal, serta merilis aplikasi ke perangkat Android.
    </p>
    <p>
      <strong>Cara membaca buku:</strong> setiap bab memuat tujuan belajar, penjelasan konsep, contoh kode, latihan, dan ringkasan. Pembaca disarankan mengetik ulang setiap contoh kode, bukan hanya menyalinnya.
    </p>
    <p>
      <strong>Catatan versi:</strong> Flutter dan Dart berkembang cepat. Perintah dan tampilan antarmuka pada buku ini mengacu pada versi stabil terbaru saat penulisan (Flutter 3.x+ dengan mesin grafis Impeller). Selalu cocokkan dengan dokumentasi resmi di <em>docs.flutter.dev</em> sebelum melakukan instalasi.
    </p>
    <p>
      Penulis mengucapkan terima kasih kepada keluarga besar PERMATA (Persatuan Mahasiswa Teknik Informatika) serta seluruh mentor teknik yang mendampingi penyusunan buku ini. Semoga buku ini menjadi tangga pijakan yang kokoh dalam meniti karir sebagai Mobile Front-End Software Engineer profesional.
    </p>
    <p class="no-indent" style="text-align: right; margin-right: 15pt; margin-top: 10pt;">
      Pamekasan, 2026<br><br>
      <strong>Alfiansyah & Tim Penulis</strong>
    </p>
  </div>

  <!-- ==============================================================
       HALAMAN DAFTAR ISI INTERAKTIF
       ============================================================== -->
  <div id="daftarisi" class="toc-page">
    <h2>DAFTAR ISI</h2>

    <div class="toc-list">
      <a href="#hakcipta" class="toc-link"><span>KETENTUAN HAK CIPTA</span><span class="toc-dots"></span><span>3</span></a>
      <a href="#katapengantar" class="toc-link"><span>KATA PENGANTAR</span><span class="toc-dots"></span><span>4</span></a>
      <a href="#daftarisi" class="toc-link"><span>DAFTAR ISI</span><span class="toc-dots"></span><span>5</span></a>

      <a href="#bab1" class="toc-chapter"><span>BAB 1 Mengenal Flutter</span><span class="toc-dots"></span><span>{p_bab1}</span></a>
      <a href="#sub1_1" class="toc-sub"><span>1.1 Apa Itu Flutter dan Mengapa Dipakai</span><span class="toc-dots"></span><span>{p_sub1_1}</span></a>
      <a href="#sub1_2" class="toc-sub"><span>1.2 Sejarah Singkat dan Posisi Flutter</span><span class="toc-dots"></span><span>{p_sub1_2}</span></a>
      <a href="#sub1_3" class="toc-sub"><span>1.3 Konsep Cross-Platform Multi-Target</span><span class="toc-dots"></span><span>{p_sub1_3}</span></a>
      <a href="#sub1_4" class="toc-sub"><span>1.4 Hubungan Erat Flutter dan Dart</span><span class="toc-dots"></span><span>{p_sub1_4}</span></a>
      <a href="#sub1_5" class="toc-sub"><span>1.5 Perbandingan: React Native, Compose, SwiftUI</span><span class="toc-dots"></span><span>{p_sub1_5}</span></a>
      <a href="#sub1_6" class="toc-sub"><span>1.6 Arsitektur: Framework, Engine, Embedder</span><span class="toc-dots"></span><span>{p_sub1_6}</span></a>

      <a href="#bab2" class="toc-chapter"><span>BAB 2 Dart yang Perlu Dikuasai Sebelum Flutter</span><span class="toc-dots"></span><span>{p_bab2}</span></a>
      <a href="#sub2_1" class="toc-sub"><span>2.1 Ulasan Singkat Sintaks Dart</span><span class="toc-dots"></span><span>{p_sub2_1}</span></a>
      <a href="#sub2_2" class="toc-sub"><span>2.2 Null Safety Modern: ?, !, ??, dan ?.</span><span class="toc-dots"></span><span>{p_sub2_2}</span></a>
      <a href="#sub2_3" class="toc-sub"><span>2.3 Asynchronous Programming: Future, async, await</span><span class="toc-dots"></span><span>{p_sub2_3}</span></a>
      <a href="#sub2_4" class="toc-sub"><span>2.4 Stream dan StreamController</span><span class="toc-dots"></span><span>{p_sub2_4}</span></a>
      <a href="#sub2_5" class="toc-sub"><span>2.5 OOP: Class, Abstract, Mixin, Extension</span><span class="toc-dots"></span><span>{p_sub2_5}</span></a>
      <a href="#sub2_6" class="toc-sub"><span>2.6 Generic dan Higher-Order Function</span><span class="toc-dots"></span><span>{p_sub2_6}</span></a>
      <a href="#sub2_7" class="toc-sub"><span>2.7 Konstruktor const dan Performa UI</span><span class="toc-dots"></span><span>{p_sub2_7}</span></a>
      <a href="#sub2_8" class="toc-sub"><span>2.8 Latihan: Operasi Asynchronous Praktis</span><span class="toc-dots"></span><span>{p_sub2_8}</span></a>

      <a href="#bab3" class="toc-chapter"><span>BAB 3 Persyaratan Sistem</span><span class="toc-dots"></span><span>{p_bab3}</span></a>
      <a href="#sub3_1" class="toc-sub"><span>3.1 Spesifikasi Perangkat Keras</span><span class="toc-dots"></span><span>{p_sub3_1}</span></a>
      <a href="#sub3_2" class="toc-sub"><span>3.2 Persyaratan Sistem Windows</span><span class="toc-dots"></span><span>{p_sub3_2}</span></a>
      <a href="#sub3_3" class="toc-sub"><span>3.3 Persyaratan Sistem Linux & KVM</span><span class="toc-dots"></span><span>{p_sub3_3}</span></a>
      <a href="#sub3_4" class="toc-sub"><span>3.4 Gambaran Perangkat Lunak Pendukung</span><span class="toc-dots"></span><span>{p_sub3_4}</span></a>
      <a href="#sub3_5" class="toc-sub"><span>3.5 Daftar Periksa (Checklist) Sebelum Mulai</span><span class="toc-dots"></span><span>{p_sub3_5}</span></a>

      <a href="#bab4" class="toc-chapter"><span>BAB 4 Instalasi di Windows</span><span class="toc-dots"></span><span>{p_bab4}</span></a>
      <a href="#sub4_1" class="toc-sub"><span>4.1 Mengaktifkan Developer Mode & Virtualisasi</span><span class="toc-dots"></span><span>{p_sub4_1}</span></a>
      <a href="#sub4_2" class="toc-sub"><span>4.2 Memasang Git for Windows</span><span class="toc-dots"></span><span>{p_sub4_2}</span></a>
      <a href="#sub4_3" class="toc-sub"><span>4.3 Mengunduh SDK & Path Bebas Spasi</span><span class="toc-dots"></span><span>{p_sub4_3}</span></a>
      <a href="#sub4_4" class="toc-sub"><span>4.4 Menambahkan flutter ke Environment PATH</span><span class="toc-dots"></span><span>{p_sub4_4}</span></a>
      <a href="#sub4_5" class="toc-sub"><span>4.5 Android Studio, SDK, dan Lisensi</span><span class="toc-dots"></span><span>{p_sub4_5}</span></a>
      <a href="#sub4_6" class="toc-sub"><span>4.6 VS Code, Ekstensi, & Android Emulator</span><span class="toc-dots"></span><span>{p_sub4_6}</span></a>
      <a href="#sub4_7" class="toc-sub"><span>4.7 Evaluasi flutter doctor & Troubleshooting</span><span class="toc-dots"></span><span>{p_sub4_7}</span></a>

      <a href="#bab5" class="toc-chapter"><span>BAB 5 Instalasi di Linux</span><span class="toc-dots"></span><span>{p_bab5}</span></a>
      <a href="#sub5_1" class="toc-sub"><span>5.1 Persiapan Distribusi & Dependensi Paket</span><span class="toc-dots"></span><span>{p_sub5_1}</span></a>
      <a href="#sub5_2" class="toc-sub"><span>5.2 Memasang Flutter SDK & PATH Environment</span><span class="toc-dots"></span><span>{p_sub5_2}</span></a>
      <a href="#sub5_3" class="toc-sub"><span>5.3 Android Studio, SDK, & Akselerasi KVM</span><span class="toc-dots"></span><span>{p_sub5_3}</span></a>
      <a href="#sub5_4" class="toc-sub"><span>5.4 Dependensi Desktop Linux & Target Web</span><span class="toc-dots"></span><span>{p_sub5_4}</span></a>
      <a href="#sub5_5" class="toc-sub"><span>5.5 Konfigurasi Editor & flutter doctor</span><span class="toc-dots"></span><span>{p_sub5_5}</span></a>

      <a href="#bab6" class="toc-chapter"><span>BAB 6 Menyiapkan Perangkat Fisik dan Editor</span><span class="toc-dots"></span><span>{p_bab6}</span></a>
      <a href="#sub6_1" class="toc-sub"><span>6.1 USB Debugging pada Perangkat Android Fisik</span><span class="toc-dots"></span><span>{p_sub6_1}</span></a>
      <a href="#sub6_2" class="toc-sub"><span>6.2 Deteksi Perangkat dengan flutter devices</span><span class="toc-dots"></span><span>{p_sub6_2}</span></a>
      <a href="#sub6_3" class="toc-sub"><span>6.3 Konfigurasi VS Code: UI Guides & settings.json</span><span class="toc-dots"></span><span>{p_sub6_3}</span></a>
      <a href="#sub6_4" class="toc-sub"><span>6.4 Android Studio sebagai Editor Pendamping</span><span class="toc-dots"></span><span>{p_sub6_4}</span></a>

      <a href="#bab7" class="toc-chapter"><span>BAB 7 Verifikasi dan Pemecahan Masalah</span><span class="toc-dots"></span><span>{p_bab7}</span></a>
      <a href="#sub7_1" class="toc-sub"><span>7.1 Analisa Hasil Diagnosis flutter doctor -v</span><span class="toc-dots"></span><span>{p_sub7_1}</span></a>
      <a href="#sub7_2" class="toc-sub"><span>7.2 Error Umum Instalasi dan Solusinya</span><span class="toc-dots"></span><span>{p_sub7_2}</span></a>
      <a href="#sub7_3" class="toc-sub"><span>7.3 Kanal Komunitas & Dokumentasi Resmi</span><span class="toc-dots"></span><span>{p_sub7_3}</span></a>

      <a href="#bab8" class="toc-chapter"><span>BAB 8 Proyek Pertama</span><span class="toc-dots"></span><span>{p_bab8}</span></a>
      <a href="#sub8_1" class="toc-sub"><span>8.1 Inisialisasi Proyek dengan flutter create</span><span class="toc-dots"></span><span>{p_sub8_1}</span></a>
      <a href="#sub8_2" class="toc-sub"><span>8.2 Struktur Folder: lib, android, ios, pubspec</span><span class="toc-dots"></span><span>{p_sub8_2}</span></a>
      <a href="#sub8_3" class="toc-sub"><span>8.3 Hot Reload vs Hot Restart</span><span class="toc-dots"></span><span>{p_sub8_3}</span></a>
      <a href="#sub8_4" class="toc-sub"><span>8.4 Mode Debug, Profile, dan Release</span><span class="toc-dots"></span><span>{p_sub8_4}</span></a>

      <a href="#bab9" class="toc-chapter"><span>BAB 9 Konsep Widget</span><span class="toc-dots"></span><span>{p_bab9}</span></a>
      <a href="#sub9_1" class="toc-sub"><span>9.1 "Everything is a Widget"</span><span class="toc-dots"></span><span>{p_sub9_1}</span></a>
      <a href="#sub9_2" class="toc-sub"><span>9.2 StatelessWidget vs StatefulWidget</span><span class="toc-dots"></span><span>{p_sub9_2}</span></a>
      <a href="#sub9_3" class="toc-sub"><span>9.3 BuildContext dan Pohon Widget</span><span class="toc-dots"></span><span>{p_sub9_3}</span></a>
      <a href="#sub9_4" class="toc-sub"><span>9.4 Widget, Element, dan RenderObject</span><span class="toc-dots"></span><span>{p_sub9_4}</span></a>
      <a href="#sub9_5" class="toc-sub"><span>9.5 Latihan: Merakit Widget Kustom Reusable</span><span class="toc-dots"></span><span>{p_sub9_5}</span></a>

      <a href="#bab10" class="toc-chapter"><span>BAB 10 Layout Dasar</span><span class="toc-dots"></span><span>{p_bab10}</span></a>
      <a href="#sub10_1" class="toc-sub"><span>10.1 Container, Padding, Margin, SizedBox</span><span class="toc-dots"></span><span>{p_sub10_1}</span></a>
      <a href="#sub10_2" class="toc-sub"><span>10.2 Row, Column, MainAxis, dan CrossAxis</span><span class="toc-dots"></span><span>{p_sub10_2}</span></a>
      <a href="#sub10_3" class="toc-sub"><span>10.3 Expanded, Flexible, dan Spacer</span><span class="toc-dots"></span><span>{p_sub10_3}</span></a>
      <a href="#sub10_4" class="toc-sub"><span>10.4 Stack dan Positioned Sumbu Z</span><span class="toc-dots"></span><span>{p_sub10_4}</span></a>
      <a href="#sub10_5" class="toc-sub"><span>10.5 Menjinakkan Error RenderFlex Overflow</span><span class="toc-dots"></span><span>{p_sub10_5}</span></a>
      <a href="#sub10_6" class="toc-sub"><span>10.6 Latihan: Membangun Kartu Profil Profesional</span><span class="toc-dots"></span><span>{p_sub10_6}</span></a>

      <a href="#bab11" class="toc-chapter"><span>BAB 11 Widget Umum</span><span class="toc-dots"></span><span>{p_bab11}</span></a>
      <a href="#sub11_1" class="toc-sub"><span>11.1 Text, TextStyle, dan Hirarki Tipografi</span><span class="toc-dots"></span><span>{p_sub11_1}</span></a>
      <a href="#sub11_2" class="toc-sub"><span>11.2 Image Aset Lokal dan Jaringan</span><span class="toc-dots"></span><span>{p_sub11_2}</span></a>
      <a href="#sub11_3" class="toc-sub"><span>11.3 Icon, IconButton, dan Ragam Tombol</span><span class="toc-dots"></span><span>{p_sub11_3}</span></a>
      <a href="#sub11_4" class="toc-sub"><span>11.4 TextField dan TextEditingController</span><span class="toc-dots"></span><span>{p_sub11_4}</span></a>
      <a href="#sub11_5" class="toc-sub"><span>11.5 Virtualisasi: ListView.builder & GridView</span><span class="toc-dots"></span><span>{p_sub11_5}</span></a>
      <a href="#sub11_6" class="toc-sub"><span>11.6 Card, ListTile, dan Divider</span><span class="toc-dots"></span><span>{p_sub11_6}</span></a>

      <a href="#bab12" class="toc-chapter"><span>BAB 12 Theming dan Material Design</span><span class="toc-dots"></span><span>{p_bab12}</span></a>
      <a href="#sub12_1" class="toc-sub"><span>12.1 Pengenalan Material Design 3</span><span class="toc-dots"></span><span>{p_sub12_1}</span></a>
      <a href="#sub12_2" class="toc-sub"><span>12.2 ThemeData, ColorScheme, useMaterial3</span><span class="toc-dots"></span><span>{p_sub12_2}</span></a>
      <a href="#sub12_3" class="toc-sub"><span>12.3 Mode Terang dan Mode Gelap Otomatis</span><span class="toc-dots"></span><span>{p_sub12_3}</span></a>
      <a href="#sub12_4" class="toc-sub"><span>12.4 Mengakses Tema dengan Theme.of(context)</span><span class="toc-dots"></span><span>{p_sub12_4}</span></a>

      <a href="#bab13" class="toc-chapter"><span>BAB 13 Navigasi</span><span class="toc-dots"></span><span>{p_bab13}</span></a>
      <a href="#sub13_1" class="toc-sub"><span>13.1 Navigator 1.0: push() dan pop()</span><span class="toc-dots"></span><span>{p_sub13_1}</span></a>
      <a href="#sub13_2" class="toc-sub"><span>13.2 Named Routes dan onGenerateRoute</span><span class="toc-dots"></span><span>{p_sub13_2}</span></a>
      <a href="#sub13_3" class="toc-sub"><span>13.3 Mengirim dan Mengembalikan Data</span><span class="toc-dots"></span><span>{p_sub13_3}</span></a>
      <a href="#sub13_4" class="toc-sub"><span>13.4 Navigasi Deklaratif Modern: go_router</span><span class="toc-dots"></span><span>{p_sub13_4}</span></a>

      <a href="#bab14" class="toc-chapter"><span>BAB 14 State Lokal</span><span class="toc-dots"></span><span>{p_bab14}</span></a>
      <a href="#sub14_1" class="toc-sub"><span>14.1 Konsep State dan Reaktivitas UI</span><span class="toc-dots"></span><span>{p_sub14_1}</span></a>
      <a href="#sub14_2" class="toc-sub"><span>14.2 setState() dan Batasannya</span><span class="toc-dots"></span><span>{p_sub14_2}</span></a>
      <a href="#sub14_3" class="toc-sub"><span>14.3 Siklus Hidup State: initState hingga dispose</span><span class="toc-dots"></span><span>{p_sub14_3}</span></a>
      <a href="#sub14_4" class="toc-sub"><span>14.4 Latihan: To-Do List Lokal Sederhana</span><span class="toc-dots"></span><span>{p_sub14_4}</span></a>

      <a href="#bab15" class="toc-chapter"><span>BAB 15 State Global dan Pola Arsitektur</span><span class="toc-dots"></span><span>{p_bab15}</span></a>
      <a href="#sub15_1" class="toc-sub"><span>15.1 Mengatasi Masalah Prop Drilling</span><span class="toc-dots"></span><span>{p_sub15_1}</span></a>
      <a href="#sub15_2" class="toc-sub"><span>15.2 Provider dan ChangeNotifier</span><span class="toc-dots"></span><span>{p_sub15_2}</span></a>
      <a href="#sub15_3" class="toc-sub"><span>15.3 Pengenalan Riverpod</span><span class="toc-dots"></span><span>{p_sub15_3}</span></a>
      <a href="#sub15_4" class="toc-sub"><span>15.4 Arsitektur BLoC & Cubit (Event & State)</span><span class="toc-dots"></span><span>{p_sub15_4}</span></a>
      <a href="#sub15_5" class="toc-sub"><span>15.5 Matriks Pemilihan Solusi State Management</span><span class="toc-dots"></span><span>{p_sub15_5}</span></a>

      <a href="#bab16" class="toc-chapter"><span>BAB 16 Formulir dan Validasi</span><span class="toc-dots"></span><span>{p_bab16}</span></a>
      <a href="#sub16_1" class="toc-sub"><span>16.1 Form dan GlobalKey&lt;FormState&gt;</span><span class="toc-dots"></span><span>{p_sub16_1}</span></a>
      <a href="#sub16_2" class="toc-sub"><span>16.2 Logika Validator Real-Time</span><span class="toc-dots"></span><span>{p_sub16_2}</span></a>
      <a href="#sub16_3" class="toc-sub"><span>16.3 Keyboard Type dan FocusNode</span><span class="toc-dots"></span><span>{p_sub16_3}</span></a>

      <a href="#bab17" class="toc-chapter"><span>BAB 17 Operasi Asynchronous di UI</span><span class="toc-dots"></span><span>{p_bab17}</span></a>
      <a href="#sub17_1" class="toc-sub"><span>17.1 FutureBuilder (Loading, Error, Data)</span><span class="toc-dots"></span><span>{p_sub17_1}</span></a>
      <a href="#sub17_2" class="toc-sub"><span>17.2 StreamBuilder untuk Data Real-Time</span><span class="toc-dots"></span><span>{p_sub17_2}</span></a>
      <a href="#sub17_3" class="toc-sub"><span>17.3 Safeguard mounted Sebelum setState</span><span class="toc-dots"></span><span>{p_sub17_3}</span></a>

      <a href="#bab18" class="toc-chapter"><span>BAB 18 Jaringan dan REST API</span><span class="toc-dots"></span><span>{p_bab18}</span></a>
      <a href="#sub18_1" class="toc-sub"><span>18.1 Konsep HTTP Client: Method & Header</span><span class="toc-dots"></span><span>{p_sub18_1}</span></a>
      <a href="#sub18_2" class="toc-sub"><span>18.2 Paket http dan dio</span><span class="toc-dots"></span><span>{p_sub18_2}</span></a>
      <a href="#sub18_3" class="toc-sub"><span>18.3 Serialisasi JSON: fromJson & toJson</span><span class="toc-dots"></span><span>{p_sub18_3}</span></a>
      <a href="#sub18_4" class="toc-sub"><span>18.4 Menangani Timeout & Error Jaringan</span><span class="toc-dots"></span><span>{p_sub18_4}</span></a>

      <a href="#bab19" class="toc-chapter"><span>BAB 19 Penyimpanan Lokal</span><span class="toc-dots"></span><span>{p_bab19}</span></a>
      <a href="#sub19_1" class="toc-sub"><span>19.1 shared_preferences untuk Key-Value</span><span class="toc-dots"></span><span>{p_sub19_1}</span></a>
      <a href="#sub19_2" class="toc-sub"><span>19.2 sqflite untuk Database Relasional SQLite</span><span class="toc-dots"></span><span>{p_sub19_2}</span></a>
      <a href="#sub19_3" class="toc-sub"><span>19.3 Hive dan NoSQL Berkecepatan Tinggi</span><span class="toc-dots"></span><span>{p_sub19_3}</span></a>
      <a href="#sub19_4" class="toc-sub"><span>19.4 Akses Path Berkas dengan path_provider</span><span class="toc-dots"></span><span>{p_sub19_4}</span></a>

      <a href="#bab20" class="toc-chapter"><span>BAB 20 Packages dan Pub.dev</span><span class="toc-dots"></span><span>{p_bab20}</span></a>
      <a href="#sub20_1" class="toc-sub"><span>20.1 Kriteria Pemilihan Paket di pub.dev</span><span class="toc-dots"></span><span>{p_sub20_1}</span></a>
      <a href="#sub20_2" class="toc-sub"><span>20.2 Menambah Dependensi & pubspec.lock</span><span class="toc-dots"></span><span>{p_sub20_2}</span></a>
      <a href="#sub20_3" class="toc-sub"><span>20.3 Mengatasi Konflik Versi Dependensi</span><span class="toc-dots"></span><span>{p_sub20_3}</span></a>

      <a href="#bab21" class="toc-chapter"><span>BAB 21 Animasi</span><span class="toc-dots"></span><span>{p_bab21}</span></a>
      <a href="#sub21_1" class="toc-sub"><span>21.1 Animasi Implisit: AnimatedContainer</span><span class="toc-dots"></span><span>{p_sub21_1}</span></a>
      <a href="#sub21_2" class="toc-sub"><span>21.2 AnimationController, Tween, & Curve</span><span class="toc-dots"></span><span>{p_sub21_2}</span></a>
      <a href="#sub21_3" class="toc-sub"><span>21.3 Hero Animation Antarlayar</span><span class="toc-dots"></span><span>{p_sub21_3}</span></a>

      <a href="#bab22" class="toc-chapter"><span>BAB 22 Gesture dan Interaksi</span><span class="toc-dots"></span><span>{p_bab22}</span></a>
      <a href="#sub22_1" class="toc-sub"><span>22.1 GestureDetector vs InkWell</span><span class="toc-dots"></span><span>{p_sub22_1}</span></a>
      <a href="#sub22_2" class="toc-sub"><span>22.2 Dismissible (Swipe-to-Delete)</span><span class="toc-dots"></span><span>{p_sub22_2}</span></a>
      <a href="#sub22_3" class="toc-sub"><span>22.3 RefreshIndicator (Pull-to-Refresh)</span><span class="toc-dots"></span><span>{p_sub22_3}</span></a>

      <a href="#bab23" class="toc-chapter"><span>BAB 23 Custom Painting</span><span class="toc-dots"></span><span>{p_bab23}</span></a>
      <a href="#sub23_1" class="toc-sub"><span>23.1 Menggambar di Kanvas GPU dengan CustomPainter</span><span class="toc-dots"></span><span>{p_sub23_1}</span></a>
      <a href="#sub23_2" class="toc-sub"><span>23.2 Studi Kasus: Diagram Donat Statistik</span><span class="toc-dots"></span><span>{p_sub23_2}</span></a>

      <a href="#bab24" class="toc-chapter"><span>BAB 24 Integrasi Fitur Perangkat</span><span class="toc-dots"></span><span>{p_bab24}</span></a>
      <a href="#sub24_1" class="toc-sub"><span>24.1 Izin Aplikasi dengan permission_handler</span><span class="toc-dots"></span><span>{p_sub24_1}</span></a>
      <a href="#sub24_2" class="toc-sub"><span>24.2 Kamera & Galeri Foto (image_picker)</span><span class="toc-dots"></span><span>{p_sub24_2}</span></a>
      <a href="#sub24_3" class="toc-sub"><span>24.3 Geolocation (geolocator) & Notifikasi</span><span class="toc-dots"></span><span>{p_sub24_3}</span></a>
      <a href="#sub24_4" class="toc-sub"><span>24.4 Platform Channels (Panggilan Kotlin/Swift)</span><span class="toc-dots"></span><span>{p_sub24_4}</span></a>

      <a href="#bab25" class="toc-chapter"><span>BAB 25 Firebase</span><span class="toc-dots"></span><span>{p_bab25}</span></a>
      <a href="#sub25_1" class="toc-sub"><span>25.1 Setup Proyek Firebase & FlutterFire CLI</span><span class="toc-dots"></span><span>{p_sub25_1}</span></a>
      <a href="#sub25_2" class="toc-sub"><span>25.2 Firebase Authentication</span><span class="toc-dots"></span><span>{p_sub25_2}</span></a>
      <a href="#sub25_3" class="toc-sub"><span>25.3 Cloud Firestore Real-Time Database</span><span class="toc-dots"></span><span>{p_sub25_3}</span></a>
      <a href="#sub25_4" class="toc-sub"><span>25.4 Push Notification dengan FCM & Kuota Gratis</span><span class="toc-dots"></span><span>{p_sub25_4}</span></a>

      <a href="#bab26" class="toc-chapter"><span>BAB 26 Internasionalisasi dan Aksesibilitas</span><span class="toc-dots"></span><span>{p_bab26}</span></a>
      <a href="#sub26_1" class="toc-sub"><span>26.1 Multi-Bahasa dengan ARB & flutter_localizations</span><span class="toc-dots"></span><span>{p_sub26_1}</span></a>
      <a href="#sub26_2" class="toc-sub"><span>26.2 Aksesibilitas Screen Reader & Semantics</span><span class="toc-dots"></span><span>{p_sub26_2}</span></a>

      <a href="#bab27" class="toc-chapter"><span>BAB 27 Pengujian (Testing)</span><span class="toc-dots"></span><span>{p_bab27}</span></a>
      <a href="#sub27_1" class="toc-sub"><span>27.1 Piramida Pengujian Aplikasi Mobile</span><span class="toc-dots"></span><span>{p_sub27_1}</span></a>
      <a href="#sub27_2" class="toc-sub"><span>27.2 Unit Testing Logika Bisnis</span><span class="toc-dots"></span><span>{p_sub27_2}</span></a>
      <a href="#sub27_3" class="toc-sub"><span>27.3 Widget Testing Antarmuka</span><span class="toc-dots"></span><span>{p_sub27_3}</span></a>
      <a href="#sub27_4" class="toc-sub"><span>27.4 Integration Testing & Mocking</span><span class="toc-dots"></span><span>{p_sub27_4}</span></a>

      <a href="#bab28" class="toc-chapter"><span>BAB 28 Performa dan Debugging</span><span class="toc-dots"></span><span>{p_bab28}</span></a>
      <a href="#sub28_1" class="toc-sub"><span>28.1 Flutter DevTools: Inspector & Memory</span><span class="toc-dots"></span><span>{p_sub28_1}</span></a>
      <a href="#sub28_2" class="toc-sub"><span>28.2 Strategi Optimasi Anti-Rebuild</span><span class="toc-dots"></span><span>{p_sub28_2}</span></a>
      <a href="#sub28_3" class="toc-sub"><span>28.3 Debugging Breakpoints di VS Code</span><span class="toc-dots"></span><span>{p_sub28_3}</span></a>

      <a href="#bab29" class="toc-chapter"><span>BAB 29 Konfigurasi Lingkungan dan Flavor</span><span class="toc-dots"></span><span>{p_bab29}</span></a>
      <a href="#sub29_1" class="toc-sub"><span>29.1 Memisahkan Dev, Staging, dan Prod</span><span class="toc-dots"></span><span>{p_sub29_1}</span></a>
      <a href="#sub29_2" class="toc-sub"><span>29.2 Konfigurasi Flavor di Android & iOS</span><span class="toc-dots"></span><span>{p_sub29_2}</span></a>
      <a href="#sub29_3" class="toc-sub"><span>29.3 Mengamankan Kunci API dengan .env</span><span class="toc-dots"></span><span>{p_sub29_3}</span></a>

      <a href="#bab30" class="toc-chapter"><span>BAB 30 Persiapan Rilis Android</span><span class="toc-dots"></span><span>{p_bab30}</span></a>
      <a href="#sub30_1" class="toc-sub"><span>30.1 Konfigurasi ApplicationId & App Name</span><span class="toc-dots"></span><span>{p_sub30_1}</span></a>
      <a href="#sub30_2" class="toc-sub"><span>30.2 Pembuatan Keystore Digital Resmi</span><span class="toc-dots"></span><span>{p_sub30_2}</span></a>
      <a href="#sub30_3" class="toc-sub"><span>30.3 Ikon Peluncur & Splash Screen</span><span class="toc-dots"></span><span>{p_sub30_3}</span></a>

      <a href="#bab31" class="toc-chapter"><span>BAB 31 Membangun dan Mendistribusikan Aplikasi</span><span class="toc-dots"></span><span>{p_bab31}</span></a>
      <a href="#sub31_1" class="toc-sub"><span>31.1 Build APK Split-ABI & Android App Bundle (.aab)</span><span class="toc-dots"></span><span>{p_sub31_1}</span></a>
      <a href="#sub31_2" class="toc-sub"><span>31.2 Prosedur Rilis di Google Play Console</span><span class="toc-dots"></span><span>{p_sub31_2}</span></a>
      <a href="#sub31_3" class="toc-sub"><span>31.3 Catatan Ekosistem iOS & macOS</span><span class="toc-dots"></span><span>{p_sub31_3}</span></a>
      <a href="#sub31_4" class="toc-sub"><span>31.4 Otomatisasi CI/CD dengan GitHub Actions</span><span class="toc-dots"></span><span>{p_sub31_4}</span></a>

      <a href="#bab32" class="toc-chapter"><span>BAB 32 Proyek Mini Terapan</span><span class="toc-dots"></span><span>{p_bab32}</span></a>
      <a href="#sub32_1" class="toc-sub"><span>32.1 Proyek 1: To-Do App Penyimpanan Lokal</span><span class="toc-dots"></span><span>{p_sub32_1}</span></a>
      <a href="#sub32_2" class="toc-sub"><span>32.2 Proyek 2: Daily Journal Firebase Cloud</span><span class="toc-dots"></span><span>{p_sub32_2}</span></a>
      <a href="#sub32_3" class="toc-sub"><span>32.3 Proyek 3: CuacaKu REST API Publik</span><span class="toc-dots"></span><span>{p_sub32_3}</span></a>
      <a href="#sub32_4" class="toc-sub"><span>32.4 Proyek 4: Katalog Kuliner E-Commerce</span><span class="toc-dots"></span><span>{p_sub32_4}</span></a>
      <a href="#sub32_5" class="toc-sub"><span>32.5 Proyek 5: Flash Quiz Micro-Animations</span><span class="toc-dots"></span><span>{p_sub32_5}</span></a>

      <a href="#bab33" class="toc-chapter"><span>BAB 33 Menuju Level Berikutnya</span><span class="toc-dots"></span><span>{p_bab33}</span></a>
      <a href="#sub33_1" class="toc-sub"><span>33.1 Fondasi Clean Architecture</span><span class="toc-dots"></span><span>{p_sub33_1}</span></a>
      <a href="#sub33_2" class="toc-sub"><span>33.2 Menyusun Portofolio Mobile Berkelas</span><span class="toc-dots"></span><span>{p_sub33_2}</span></a>
      <a href="#sub33_3" class="toc-sub"><span>33.3 Roadmap Karir & Komunitas Engineer</span><span class="toc-dots"></span><span>{p_sub33_3}</span></a>

      <a href="#lamp_a" class="toc-chapter"><span>LAMPIRAN A: Glosarium Istilah Flutter & Dart</span><span class="toc-dots"></span><span>{p_lamp_a}</span></a>
      <a href="#lamp_b" class="toc-chapter"><span>LAMPIRAN B: Cheat Sheet Perintah Terminal</span><span class="toc-dots"></span><span>{p_lamp_b}</span></a>
      <a href="#lamp_c" class="toc-chapter"><span>LAMPIRAN C: Katalog Widget Esensial</span><span class="toc-dots"></span><span>{p_lamp_c}</span></a>
      <a href="#lamp_d" class="toc-chapter"><span>LAMPIRAN D: Diagnosis Common Errors & Solusi</span><span class="toc-dots"></span><span>{p_lamp_d}</span></a>
      <a href="#lamp_e" class="toc-chapter"><span>LAMPIRAN E: Sumber Belajar & Dokumentasi</span><span class="toc-dots"></span><span>{p_lamp_e}</span></a>
    </div>
  </div>
"""

