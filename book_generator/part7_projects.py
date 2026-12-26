# -*- coding: utf-8 -*-
"""
Proyek Praktik & Portofolio (Bab 32 & Bab 33)
"""

def generate_part7():
    return """
  <!-- ==============================================================
       BAB 32: PROYEK MINI TERAPAN
       ============================================================== -->
  <div id="bab32" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 32</div>
    </div>
    <div class="chapter-title-text">Proyek Mini Terapan</div>
  </div>

  <p>
    Teori terbaik dalam rekayasa perangkat lunak adalah praktik langsung di medan nyata. Bab ini merangkum cetak biru lima proyek aplikasi mobile komersial yang mengasah spektrum keahlian Anda dari hulu ke hilir.
  </p>

  <h3 id="sub32_1" class="subbab">32.1 Proyek 1: To-Do App Penyimpanan Lokal</h3>
  <p class="no-indent">
    <strong>Fokus:</strong> <code>ListView.builder</code> tervirtualisasi, gestur geser <code>Dismissible</code>, dialog validasi tugas, dan operasi CRUD database lokal SQLite/Hive.
  </p>

  <h3 id="sub32_2" class="subbab">32.2 Proyek 2: Daily Journal Firebase Cloud</h3>
  <p class="no-indent">
    <strong>Fokus:</strong> Otentikasi Google Sign-In via Firebase Auth, pengambilan gambar dengan <code>image_picker</code>, dan sinkronisasi real-time via Cloud Firestore.
  </p>

  <h3 id="sub32_3" class="subbab">32.3 Proyek 3: CuacaKu REST API Publik</h3>
  <p class="no-indent">
    <strong>Fokus:</strong> Integrasi <code>geolocator</code> untuk koordinat GPS pengguna, konsumsi REST API OpenWeatherMap, animasi *shimmer loading*, dan error handling offline.
  </p>

  <h3 id="sub32_4" class="subbab">32.4 Proyek 4: Katalog Kuliner E-Commerce</h3>
  <p class="no-indent">
    <strong>Fokus:</strong> Etalase <code>GridView.builder</code> 2 kolom, manajemen state Provider untuk keranjang belanja reaktif, animasi tombol melayang, dan rincian transaksi.
  </p>

  <h3 id="sub32_5" class="subbab">32.5 Proyek 5: Flash Quiz Micro-Animations</h3>
  <p class="no-indent">
    <strong>Fokus:</strong> Penghitung waktu mundur asinkron, transisi kartu soal widget <code>Hero</code>, animasi grafik skor bertingkat, dan getaran sentuhan haptic.
  </p>


  <!-- ==============================================================
       BAB 33: MENUJU LEVEL BERIKUTNYA
       ============================================================== -->
  <div id="bab33" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 33</div>
    </div>
    <div class="chapter-title-text">Menuju Level Berikutnya</div>
  </div>

  <p>
    Selamat! Anda telah menguasai seluruh spektrum fundamental rekayasa Flutter dari nol. Kini saatnya melangkah lebih jauh menuju standar profesional industri teknologi global.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/clean_architecture_diagram.png" alt="Struktur Clean Architecture">
    <div class="book-caption">GAMBAR : Tiga pilar Clean Architecture: Presentation Layer (UI), Domain Layer (Bisnis Murni), dan Data Layer (Remote API & Database Lokal).</div>
  </div>

  <h3 id="sub33_1" class="subbab">33.1 Fondasi Clean Architecture</h3>
  <p>
    Pada proyek berskala besar dengan puluhan insinyur, menjaga agar kode tidak saling membelit (*spaghetti code*) dilakukan dengan menerapkan prinsip <strong>Clean Architecture</strong> karya Robert C. Martin (Uncle Bob). Proyek dipisahkan secara tegas menjadi tiga lapisan mandiri:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Presentation Layer:</strong> Berisi widget antarmuka, tata letak layar, dan pengendali state (BLoC/Cubit/Provider). Lapisan ini bertugas menampilkan data ke pengguna dan menangkap input sentuhan.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Domain Layer:</strong> Inti bisnis paling berharga yang ditulis murni menggunakan bahasa Dart. Memuat entitas bisnis (*Entities*), aturan logika (*Use Cases*), dan kontrak antarmuka repositori. Lapisan ini 100% independen dan dilarang keras mengimpor pustaka Flutter UI maupun SDK pihak ketiga!</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Data Layer:</strong> Mengimplementasikan kontrak repositori dari domain layer. Bertanggung jawab menghubungkan aplikasi ke sumber data eksternal, baik melalui remote API (Dio/Retrofit) maupun basis data lokal (SQLite/Hive).</span></p>

  <h3 id="sub33_2" class="subbab">33.2 Menyusun Portofolio Mobile Berkelas</h3>
  <p>
    Kredibilitas seorang software engineer dibuktikan melalui karya nyata. Publikasikan minimal tiga proyek terbaik Anda ke repositori GitHub pribadi. Lengkapi berkas <code>README.md</code> dengan tangkapan layar beresolusi tinggi, GIF animasi demo alur transaksi, diagram arsitektur sistem, serta tautan unduh berkas APK rilis agar perekrut dapat langsung mencoba karya Anda di ponsel mereka.
  </p>

  <h3 id="sub33_3" class="subbab">33.3 Roadmap Karir & Komunitas Engineer</h3>
  <p>
    Lanjutkan petualangan belajar Anda dengan mendalami komunikasi GraphQL, manajemen memori GPU tingkat lanjut via DevTools, implementasi Secure Storage untuk data perbankan, serta aktif berkontribusi di komunitas Flutter global.
  </p>

  <div class="section-summary-title">Ringkasan Bab 32-33:</div>
  <p>
    Kematangan rekayasa front-end mobile terbukti dari kemampuan merakit produk komersial yang utuh, penerapan Clean Architecture yang modular dan mudah diuji, serta etos belajar berkelanjutan di tengah pesatnya perkembangan ekosistem mobile dunia.
  </p>
"""
