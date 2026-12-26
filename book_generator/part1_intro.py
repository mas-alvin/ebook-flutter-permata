# -*- coding: utf-8 -*-
"""
Pengenalan Flutter (Bab 1 & Bab 2)
"""

def generate_part1():
    return """
  <!-- ==============================================================
       BAB 1: MENGENAL FLUTTER
       ============================================================== -->
  <div id="bab1" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 1</div>
    </div>
    <div class="chapter-title-text">Mengenal Flutter</div>
  </div>

  <p>
    Selamat datang di pos awal perjalanan rekayasa aplikasi mobile modern. Sebelum Anda membangun aplikasi komersial yang digunakan oleh ribuan pengguna di Play Store maupun App Store, penting untuk memahami filosofi perancangan, latar belakang penciptaan, serta cara kerja mesin grafis Flutter dalam mewujudkan antarmuka yang responsif dan memukau.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab1_mental_model.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab1_mental_model.jpg'" alt="Mental Model Flutter">
    <div class="book-caption">GAMBAR : Mental model Flutter: Konsep balok Lego Widget Tree dan pelukis digital Impeller yang melukis 120 FPS langsung di atas kanvas GPU.</div>
  </div>

  <h3 id="sub1_1" class="subbab">1.1 Apa Itu Flutter dan Mengapa Dipakai</h3>
  <p>
    Flutter adalah perangkat pengembangan antarmuka (UI toolkit) sumber terbuka (*open source*) yang dikembangkan oleh Google. Tujuan utamanya adalah memungkinkan pengembang membangun aplikasi berperforma tinggi yang dapat dikompilasi secara *native* ke berbagai platform—Android, iOS, web, Windows, macOS, hingga Linux—hanya dari satu basis kode tunggal (*single codebase*).
  </p>
  <p>
    Alasan utama industri teknologi global beralih ke Flutter terletak pada efisiensi waktu dan konsistensi rekayasa. Di era sebelumnya, perusahaan terpaksa merekrut dua tim pengembang terpisah: satu tim menulis kode Java atau Kotlin untuk platform Android, sementara tim lain menulis kode Objective-C atau Swift untuk iOS. Pendekatan konvensional ini melipatgandakan biaya pengembangan, memperlambat peluncuran fitur baru, dan kerap kali menghasilkan disparitas tampilan antarmuka. Dengan Flutter, satu tim dapat merilis fitur identik secara bersamaan di kedua platform tanpa mengorbankan kecepatan maupun kualitas visual.
  </p>
  <p>
    Berbeda dari teknologi *hybrid* generasi lama seperti Apache Cordova atau Ionic yang membungkus situs web lambat di dalam kontainer *WebView*, Flutter beroperasi layaknya mesin grafis video game (*game engine*). Flutter tidak bergantung pada komponen widget bawaan sistem operasi yang kaku, melainkan mengendalikan dan melukis langsung setiap piksel di layar menggunakan subsistem perenderan mandiri berkecepatan 60 hingga 120 bingkai per detik (*frames per second* / FPS).
  </p>

  <h3 id="sub1_2" class="subbab">1.2 Sejarah Singkat dan Posisi Flutter</h3>
  <p>
    Proyek Flutter pertama kali diperkenalkan kepada publik pada ajang konferensi Google I/O 2015 dengan nama sandi <em>Sky</em>. Pada demonstrasi awalnya, tim pengembang Google memperlihatkan kemampuan mesin perenderan grafis yang sanggup menggambar antarmuka Android secara konstan pada kecepatan 120 FPS tanpa terjadi *jank* (patah-patah animasi).
  </p>
  <p>
    Setelah melalui penyempurnaan arsitektur besar-besaran, Flutter versi 1.0 resmi dirilis secara global pada Desember 2018. Sejak tonggak bersejarah tersebut, ekosistem Flutter berkembang pesat. Dukungan terhadap platform web dan desktop (Windows, macOS, Linux) diresmikan pada rilis Flutter 2 dan Flutter 3. Berdasarkan survei tahunan Stack Overflow Developer Survey, Flutter konsisten menempati peringkat teratas sebagai *framework cross-platform* paling dicintai (*most loved*) dan paling banyak digunakan oleh para profesional di seluruh dunia.
  </p>

  <h3 id="sub1_3" class="subbab">1.3 Konsep Cross-Platform: Satu Basis Kode untuk Semua</h3>
  <p>
    Paradigma *cross-platform* yang diusung Flutter berfokus pada keseragaman logika dan estetika. Anda menulis satu file logika validasi formulir atau rancangan kartu produk, dan kode tersebut dieksekusi secara presisi di layar ponsel Android murah, iPhone kelas atas, hingga monitor desktop beresolusi 4K.
  </p>
  <p>
    Keunggulan mutlak dari pendekatan ini adalah jaminan *pixel-perfect consistency*. Jika sebuah tombol dirancang memiliki radius sudut lengkung 12 piksel dengan bayangan lembut berwarna biru, maka tampilan tombol tersebut akan terlihat 100% identik di semua perangkat pengguna. Pengembang tidak perlu lagi menulis logika perbaikan khusus (*patch*) hanya untuk menyesuaikan perbedaan versi sistem operasi Android 8, Android 12, maupun iOS 17.
  </p>

  <h3 id="sub1_4" class="subbab">1.4 Hubungan Erat Flutter dan Dart</h3>
  <p>
    Banyak pengembang pemula bertanya mengapa Google memilih bahasa **Dart** ketimbang bahasa yang sudah populer seperti JavaScript atau Python. Keputusan strategis ini didasarkan pada dua mode kompilasi unik yang dimiliki oleh Dart:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Just-In-Time (JIT) Compilation:</strong> Pada masa pengembangan (development mode), mesin Dart mengompilasi kode secara instan saat program berjalan. Kemampuan ini menjadi motor penggerak fitur legendaris <em>Hot Reload</em>, di mana perubahan warna atau tata letak kode langsung terpantul di layar emulator hanya dalam waktu 0,3 detik tanpa menghilangkan data yang sudah diisi pengguna.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Ahead-Of-Time (AOT) Compilation:</strong> Saat aplikasi dipersiapkan untuk rilis ke toko aplikasi (production mode), Dart mengompilasi seluruh kode sumber menjadi instruksi biner mesin fisik ARM atau x86 asli (*native machine code*). Hasilnya adalah aplikasi mandiri yang diluncurkan seketika dan memiliki performa komputasi setara dengan aplikasi native murni.</span></p>

  <h3 id="sub1_5" class="subbab">1.5 Perbandingan: React Native, Compose, SwiftUI</h3>
  <p>
    Untuk memahami posisi teknologi ini di lanskap industri mobile, mari kita telaah matriks perbandingan antara Flutter dan alternatif kompetitor utamanya:
  </p>
  <table class="book-table">
    <tr>
      <th>Kriteria</th>
      <th>Flutter</th>
      <th>React Native</th>
      <th>Native (Compose/SwiftUI)</th>
    </tr>
    <tr>
      <td><strong>Bahasa</strong></td>
      <td>Dart murni</td>
      <td>JavaScript / TypeScript</td>
      <td>Kotlin (Android) / Swift (iOS)</td>
    </tr>
    <tr>
      <td><strong>Mekanisme UI</strong></td>
      <td>Melukis piksel mandiri di kanvas GPU</td>
      <td>Jembatan (bridge) ke widget bawaan OS</td>
      <td>Komponen bawaan platform OS masing-masing</td>
    </tr>
    <tr>
      <td><strong>Konsistensi UI</strong></td>
      <td>100% Identik di semua merk ponsel</td>
      <td>Bisa berbeda mengikuti versi OS klien</td>
      <td>Sangat terikat pada ekosistem platform</td>
    </tr>
    <tr>
      <td><strong>Performa Render</strong></td>
      <td>Sangat tinggi (Engine Impeller / Vulkan)</td>
      <td>Tergantung overhead komunikasi bridge</td>
      <td>Puncak native sesuai panduan vendor</td>
    </tr>
  </table>

  <h3 id="sub1_6" class="subbab">1.6 Arsitektur Flutter: Framework, Engine, Embedder</h3>
  <p>
    Secara struktural, arsitektur internal Flutter tersusun atas tiga lapisan hierarki yang bekerja harmonis dari tingkat pengembang hingga perangkat keras:
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/flutter_architecture_diagram.png" alt="Arsitektur Layer Flutter">
    <div class="book-caption">GAMBAR : Tiga lapisan arsitektur Flutter: Framework tingkat tinggi (Dart), Engine grafis (C++/Impeller), dan Embedder host native.</div>
  </div>

  <p class="num-item"><span class="n-badge">1.</span><span><strong>Framework Layer (Dart):</strong> Lapisan teratas tempat para software engineer berinteraksi sehari-hari. Berisi blok pembangun Material Design (gaya Android), Cupertino (gaya iOS), sistem tata letak (Layout), animasi, serta penanganan gestur sentuhan.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Engine Layer (C/C++):</strong> Jantung komputasi Flutter yang bertugas melukis piksel ke layar. Memuat mesin grafis modern <strong>Impeller</strong> yang memanfaatkan API Vulkan dan Metal, mesin virtual eksekusi Dart (Dart VM), serta modul teks tipografi HarfBuzz.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Embedder Layer (Platform-Specific):</strong> Titik penghubung spesifik sistem operasi host. Bertanggung jawab menginisialisasi benang eksekusi (*threads*), menangani perputaran layar, serta menjembatani akses ke modul perangkat keras seperti sensor kamera dan GPS melalui Platform Channels.</span></p>

  <div class="section-summary-title">Ringkasan Bab 1:</div>
  <p>
    Flutter merevolusi rekayasa aplikasi mobile dengan menghadirkan kontrol mutlak atas setiap piksel melalui mesin render grafis mandiri. Didukung oleh fleksibilitas kompilasi JIT dan performa kilat AOT dari bahasa Dart, Flutter menyatukan produktivitas kilat Hot Reload dengan kecepatan eksekusi 120 FPS siap produksi.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Jelaskan dengan kata-kata Anda sendiri apa perbedaan cara kerja antara Flutter yang melukis di kanvas GPU dengan React Native yang menggunakan jembatan widget OEM!</li>
    <li>Mengapa fitur Hot Reload pada Flutter dapat mempercepat siklus eksperimen antarmuka hingga 10 kali lipat dibanding pengkodean native lama?</li>
  </ol>


  <!-- ==============================================================
       BAB 2: DART YANG PERLU DIKUASAI SEBELUM FLUTTER
       ============================================================== -->
  <div id="bab2" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 2</div>
    </div>
    <div class="chapter-title-text">Dart yang Perlu Dikuasai Sebelum Flutter</div>
  </div>

  <p>
    Karena seluruh ekosistem Flutter ditulis murni menggunakan bahasa pemrograman Dart, pemahaman terhadap idiom dan sintaks modern Dart adalah tiket utama Anda. Bab ini mengupas fondasi penting Dart yang akan menjadi kebiasaan harian Anda saat merakit antarmuka mobile.
  </p>

  <h3 id="sub2_1" class="subbab">2.1 Ulasan Singkat Sintaks Dart</h3>
  <p>
    Dart adalah bahasa pemrograman bertipe statis (*statically typed*) yang dilengkapi dengan inferensi tipe modern. Artinya, Anda dapat mendeklarasikan tipe variabel secara eksplisit demi kejelasan struktur, atau memanfaatkan kata kunci <code>var</code> dan <code>final</code> agar kompiler menentukan tipenya secara otomatis.
  </p>
  <p class="no-indent">
    Untuk membuat fungsi utama pengeksekusi program dengan deklarasi variabel yang aman, perhatikan contoh kode berikut:
  </p>
  <pre class="code-block"><span class="com">// Program pembuka untuk mendeklarasikan data aplikasi secara aman</span>
<span class="kwd">void</span> main() {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">String</span> namaAplikasi = <span class="str">'BiteGo Delivery'</span>;
<span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">double</span> versi = <span class="num">2.4</span>;
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">int</span> totalMenu = <span class="num">45</span>;
<span class="guide">┆ </span>print(<span class="str">'Selamat datang di $namaAplikasi (v$versi) - Menyajikan $totalMenu menu.'</span>);
}</pre>
  <p>
    Pada kode di atas, fungsi <code>main()</code> adalah titik masuk (*entry point*) eksekusi program. Kata kunci <code>final</code> menandai bahwa variabel <code>namaAplikasi</code> tidak dapat diubah setelah diisi nilainya, sedangkan <code>const</code> menetapkan nilai konstan yang dibekukan sejak waktu kompilasi. Sintaks <code>$namaAplikasi</code> merupakan *string interpolation* yang memudahkan penyisipan variabel langsung ke dalam teks.
  </p>

  <h3 id="sub2_2" class="subbab">2.2 Null Safety Modern: ?, !, ??, dan ?.</h3>
  <p>
    Di masa lalu, penyebab paling umum terjadinya aplikasi mobile menutup tiba-tiba (*crash*) adalah kesalahan nilai kosong tanpa rujukan atau *Null Pointer Exception*. Dart memecahkan masalah klasik ini secara tuntas melalui fitur <strong>Sound Null Safety</strong>. Secara bawaan, seluruh variabel di Dart bersifat *non-nullable*, artinya variabel tersebut dijamin memiliki nilai dan mustahil bernilai <code>null</code>.
  </p>
  <p>
    Jika sebuah variabel memang memiliki peluang untuk tidak memiliki nilai (misalnya data nama tengah pengguna yang bersifat opsional), Anda wajib menambahkan tanda tanya (<code>?</code>) di belakang tipe data. Empat operator kunci berikut menjadi penyelamat utama Anda saat berhadapan dengan data opsional:
  </p>
  <pre class="code-block"><span class="com">// Contoh penanganan variabel opsional yang rentan bernilai null</span>
<span class="kwd">void</span> ujiNullSafety() {
<span class="guide">┆ </span><span class="cls">String</span>? alamatKirim; <span class="com">// Boleh bernilai null (opsional)</span>
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// 1. Operator ?. (Null-aware access) dan ?? (If-null fallback)</span>
<span class="guide">┆ </span><span class="cls">int</span> panjangAlamat = alamatKirim?.length ?? <span class="num">0</span>;
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// 2. Operator ! (Null assertion operator) - Gunakan hanya jika 100% yakin</span>
<span class="guide">┆ </span>alamatKirim = <span class="str">'Jl. Malioboro No. 12'</span>;
<span class="guide">┆ </span><span class="cls">String</span> alamatPasti = alamatKirim!;
<span class="guide">┆ </span>
<span class="guide">┆ </span>print(<span class="str">'Panjang alamat: $panjangAlamat karakter. Alamat tujuan: $alamatPasti'</span>);
}</pre>
  <p>
    Operator <code>?.</code> memeriksa apakah variabel bernilai null sebelum membaca properti; jika null, operasi tidak akan membuat aplikasi error melainkan langsung menghasilkan nilai null. Operator <code>??</code> berfungsi sebagai nilai cadangan (*default fallback*), sehingga bila nilai di sisi kiri null, nilai di sisi kanan (dalam hal ini angka 0) yang akan digunakan. Terakhir, tanda seru <code>!</code> menegaskan kepada kompiler bahwa variabel tersebut sudah dipastikan terisi nilai.
  </p>

  <h3 id="sub2_3" class="subbab">2.3 Asynchronous Programming: Future, async, await</h3>
  <p>
    Aplikasi mobile berinteraksi intensif dengan dunia luar: mengunduh daftar produk dari server internet, mengunggah foto profil, atau membaca file dari database lokal. Operasi-operasi ini membutuhkan waktu beberapa milidetik hingga beberapa detik. Jika operasi tersebut dijalankan secara sinkron (*blocking*), maka tampilan antarmuka ponsel akan membeku total dan layar sentuh tidak dapat merespons interaksi pengguna.
  </p>
  <p class="no-indent">
    Untuk menangani operasi latar belakang tanpa membekukan layar, kita menggunakan objek <code>Future</code> dipadukan dengan kata kunci <code>async</code> dan <code>await</code>:
  </p>
  <pre class="code-block"><span class="com">// Fungsi simulasi pengambilan data profil pengguna dari server cloud</span>
<span class="cls">Future</span>&lt;<span class="cls">String</span>&gt; ambilDataProfil(<span class="cls">String</span> userId) <span class="kwd">async</span> {
<span class="guide">┆ </span><span class="com">// Menunggu simulasi respons jaringan selama 2 detik di latar belakang</span>
<span class="guide">┆ </span><span class="kwd">await</span> <span class="cls">Future</span>.delayed(<span class="kwd">const</span> <span class="cls">Duration</span>(seconds: <span class="num">2</span>));
<span class="guide">┆ </span><span class="kwd">return</span> <span class="str">'Alfiansyah - Mobile Engineer (ID: $userId)'</span>;
}

<span class="kwd">void</span> main() <span class="kwd">async</span> {
<span class="guide">┆ </span>print(<span class="str">'Memulai pemanggilan server...'</span>);
<span class="guide">┆ </span><span class="kwd">final</span> profil = <span class="kwd">await</span> ambilDataProfil(<span class="str">'DEV-889'</span>);
<span class="guide">┆ </span>print(<span class="str">'Data sukses diterima: $profil'</span>);
}</pre>
  <p>
    Fungsi dengan penanda <code>async</code> akan selalu mengembalikan objek <code>Future</code>. Kata kunci <code>await</code> memerintahkan eksekusi untuk menunggu hasil dari operasi asinkron hingga selesai, sementara thread utama rendering antarmuka tetap berjalan mulus dengan animasi yang lancar.
  </p>

  <h3 id="sub2_4" class="subbab">2.4 Stream dan StreamController</h3>
  <p>
    Jika <code>Future</code> mewakili satu nilai tunggal yang akan tiba di masa depan (seperti pesanan kopi yang diantar satu kali), maka <code>Stream</code> adalah pipa aliran data berkelanjutan yang dapat memancarkan nilai baru secara berulang kali. Contoh nyata penggunaan Stream pada aplikasi nyata mencakup pelacakan posisi GPS kurir makanan secara real-time, penerimaan pesan obrolan (*chat*) yang terus masuk, atau pembaruan status transfer file.
  </p>

  <h3 id="sub2_5" class="subbab">2.5 OOP: Class, Abstract, Mixin, Extension</h3>
  <p>
    Flutter mengadopsi paradigma Berorientasi Objek (*Object-Oriented Programming* / OOP) secara menyeluruh. Selain pewarisan kelas (*inheritance*) standar, Dart menyediakan fitur istimewa bernama <strong>mixin</strong> dan <strong>extension method</strong>. Mixin memungkinkan kita menyuntikkan sekumpulan fungsi ke dalam banyak kelas tanpa terikat pada hierarki kelas induk tunggal yang kaku.
  </p>
  <p class="no-indent">
    Berikut adalah contoh pembuatan mixin untuk validasi email dan penerapannya pada kelas formulir:
  </p>
  <pre class="code-block"><span class="com">// Mixin logika reusable untuk validasi string input</span>
<span class="kwd">mixin</span> <span class="cls">ValidasiEmail</span> {
<span class="guide">┆ </span><span class="kwd">bool</span> cekEmailValid(<span class="cls">String</span> email) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> email.contains(<span class="str">'@'</span>) &amp;&amp; email.contains(<span class="str">'.'</span>);
<span class="guide">┆ </span>}
}

<span class="com">// Menerapkan kemampuan mixin ke dalam kelas dengan kata kunci 'with'</span>
<span class="kwd">class</span> <span class="cls">FormPendaftaran</span> <span class="kwd">with</span> <span class="cls">ValidasiEmail</span> {
<span class="guide">┆ </span><span class="kwd">void</span> prosesPendaftaran(<span class="cls">String</span> emailPengguna) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">if</span> (cekEmailValid(emailPengguna)) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>print(<span class="str">'Format email $emailPengguna valid. Melanjutkan pendaftaran...'</span>);
<span class="guide">┆ </span><span class="guide">┆ </span>} <span class="kwd">else</span> {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>print(<span class="str">'Error: Format email $emailPengguna tidak valid!'</span>);
<span class="guide">┆ </span><span class="guide">┆ </span>}
<span class="guide">┆ </span>}
}</pre>
  <p>
    Dengan sintaks <code>class FormPendaftaran with ValidasiEmail</code>, kelas formulir tersebut langsung mewarisi metode <code>cekEmailValid()</code>. Pola ini sangat populer di Flutter, misalnya saat menggunakan <code>SingleTickerProviderStateMixin</code> untuk mengendalikan animasi.
  </p>

  <h3 id="sub2_6" class="subbab">2.6 Generic dan Higher-Order Function</h3>
  <p>
    Saat mengelola data aplikasi seperti daftar produk atau isi keranjang belanja, kita menggunakan tipe *generic* seperti <code>List&lt;Product&gt;</code> atau <code>Map&lt;String, dynamic&gt;</code> untuk menjamin keamanan tipe (*type safety*). Dart juga menyediakan fungsi tingkat tinggi (*higher-order functions*) bawaan yang elegan seperti <code>map()</code>, <code>where()</code>, dan <code>reduce()</code> untuk menyaring dan mentransformasi data tanpa perlu menulis perulangan *for-loop* yang berbelit-belit.
  </p>

  <h3 id="sub2_7" class="subbab">2.7 Konstruktor const dan Performa UI</h3>
  <p>
    Kata kunci <code>const</code> pada pembuatan widget adalah rahasia terbesar performa tinggi aplikasi Flutter. Ketika sebuah widget diinisialisasi dengan kata kunci <code>const</code>, Flutter menyimpannya sebagai objek tunggal yang kekal (*immutable canonical instance*) di memori. Saat antarmuka mengalami pembaruan (*rebuild*), mesin Flutter cukup memeriksa referensi memori tersebut dan melewati proses gambar ulang untuk widget bersangkutan. Hal ini menghemat ribuan siklus komputasi prosesor dan memperpanjang daya tahan baterai ponsel pengguna.
  </p>

  <h3 id="sub2_8" class="subbab">2.8 Latihan: Operasi Asynchronous Praktis</h3>
  <p class="no-indent">
    Untuk menguji pemahaman Anda mengenai integrasi kelas, konstruktor const, dan operasi asinkron, perhatikan dan jalankan program verifikasi sesi berikut:
  </p>
  <pre class="code-block"><span class="com">// Model sesi autentikasi pengguna dengan pemeriksaan token asinkron</span>
<span class="kwd">class</span> <span class="cls">SesiPengguna</span> {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">String</span> authToken;
<span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">SesiPengguna</span>(<span class="kwd">this</span>.authToken);
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="cls">Future</span>&lt;<span class="kwd">bool</span>&gt; validasiTokenOnline() <span class="kwd">async</span> {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">await</span> <span class="cls">Future</span>.delayed(<span class="kwd">const</span> <span class="cls">Duration</span>(milliseconds: <span class="num">600</span>)); <span class="com">// Jeda jaringan</span>
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> authToken.startsWith(<span class="str">'SECURE_'</span>);
<span class="guide">┆ </span>}
}

<span class="kwd">void</span> main() <span class="kwd">async</span> {
<span class="guide">┆ </span><span class="kwd">const</span> sesiAktif = <span class="cls">SesiPengguna</span>(<span class="str">'SECURE_TOKEN_XYZ123'</span>);
<span class="guide">┆ </span>print(<span class="str">'Memeriksa kredensial sesi...'</span>);
<span class="guide">┆ </span><span class="kwd">final</span> hasil = <span class="kwd">await</span> sesiAktif.validasiTokenOnline();
<span class="guide">┆ </span>print(<span class="str">'Hasil Otentikasi: ${hasil ? "AKSES DITERIMA" : "TOKEN TIDAK VALID"}'</span>);
}</pre>
  <p>
    Pada program di atas, kelas <code>SesiPengguna</code> memiliki konstruktor <code>const</code> yang menerima token keamanan. Fungsi <code>validasiTokenOnline()</code> menyimulasikan verifikasi ke server auth secara asinkron. Di dalam <code>main()</code>, hasil verifikasi ditunggu dengan kata kunci <code>await</code> sebelum mencetak status akses akhir ke konsol.
  </p>

  <div class="section-summary-title">Ringkasan Bab 2:</div>
  <p>
    Kekuatan dan kenyamanan membangun aplikasi Flutter bersumber langsung dari keunggulan fitur Dart modern. Sound Null Safety melenyapkan bug null pointer, pemrograman asinkron berbasis Future dan Stream menjamin antarmuka tetap responsif, dan optimalisasi konstruktor <code>const</code> menjadi pilar utama efisiensi rendering antarmuka berkecepatan 120 FPS.
  </p>

  <div class="section-summary-title">Latihan Mandiri:</div>
  <ol class="exercise-list">
    <li>Tuliskan sebuah fungsi asinkron yang menerima parameter harga belanja (<code>int</code>) dan mengembalikan harga setelah potongan diskon 15% setelah jeda 1 detik!</li>
    <li>Buatlah kelas model <code>Produk</code> dengan konstruktor const yang memuat properti <code>id</code>, <code>nama</code>, dan harga opsional (<code>double?</code>), lalu tangani nilai null-nya menggunakan operator fallback <code>??</code>!</li>
  </ol>
"""
