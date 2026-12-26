# -*- coding: utf-8 -*-
"""
Fondasi Flutter (Bab 8, 9, 10, 11, 12, 13)
"""

def generate_part3():
    return """
  <!-- ==============================================================
       BAB 8: PROYEK PERTAMA
       ============================================================== -->
  <div id="bab8" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 8</div>
    </div>
    <div class="chapter-title-text">Proyek Pertama</div>
  </div>

  <p>
    Kini komputer kerja Anda telah terkonfigurasi sempurna. Saatnya kita mengambil langkah praktis pertama: menginisialisasi proyek mobile perdana, membedah struktur pohon foldernya, dan memahami bagaimana siklus kompilasi bekerja di tangan pengembang.
  </p>

  <h3 id="sub8_1" class="subbab">8.1 Inisialisasi Proyek dengan flutter create</h3>
  <p>
    Untuk memulai sebuah aplikasi baru, kita tidak perlu merakit berkas konfigurasi Android dan iOS dari awal secara manual. Flutter menyediakan generator otomatis berstandar industri melalui perintah <code>flutter create</code>. Perintah ini menyusun seluruh kerangka proyek (*scaffolding*), mulai dari berkas manifes Android, berkas konfigurasi Xcode iOS, hingga template kode utama di bahasa Dart.
  </p>
  <p class="no-indent">
    Untuk membuat dan langsung menjalankan proyek perdana di perangkat target, ketikkan perintah terminal berikut:
  </p>
  <pre class="code-block"><span class="com">// Membuat proyek baru bernama halo_flutter dan menjalankannya</span>
<span class="kwd">flutter</span> <span class="prop">create</span> halo_flutter
<span class="kwd">cd</span> halo_flutter
<span class="kwd">flutter</span> <span class="prop">run</span></pre>
  <p>
    Perintah <code>flutter create halo_flutter</code> membentuk folder proyek lengkap. Masuk ke dalam direktori dengan <code>cd halo_flutter</code>, lalu perintah <code>flutter run</code> akan mendeteksi emulator atau ponsel yang aktif, mengompilasi kode sumber, dan meluncurkan aplikasi demo *Counter App* bawaan Google ke layar perangkat.
  </p>

  <h3 id="sub8_2" class="subbab">8.2 Struktur Folder: lib, android, ios, pubspec</h3>
  <p>
    Buka folder proyek Anda di VS Code. Anda akan melihat susunan folder utama berikut:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>lib/ (Library):</strong> Jantung utama pengembangan. Sekitar 95% kode aplikasi, logika bisnis, dan antarmuka visual Anda ditulis di folder ini, yang selalu diawali dari file gerbang utama <code>lib/main.dart</code>.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>android/ & ios/:</strong> Rumah proyek native yang berisi konfigurasi Gradle untuk Android dan Runner Xcode untuk iOS. Berkas ini hanya disentuh saat mengatur perizinan kamera/GPS atau kunci rilis.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>pubspec.yaml:</strong> Berkas manifest pengendali proyek. Di sinilah Anda mendaftarkan paket pustaka eksternal dari pub.dev, aset gambar lokal, serta jenis huruf (*custom font*).</span></p>

  <h3 id="sub8_3" class="subbab">8.3 Hot Reload vs Hot Restart</h3>
  <p>
    Salah satu daya tarik terbesar Flutter adalah kecepatan eksperimen kode berkat dua mekanisme penyegaran (*refresh*) instan:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Hot Reload (Tekan huruf 'r'):</strong> Menyuntikkan perubahan kode UI ke mesin Dart VM dalam waktu kurang dari 1 detik tanpa mematikan aplikasi. State data (seperti angka counter yang sedang bertambah atau teks formulir) tetap dipertahankan.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Hot Restart (Tekan huruf 'R'):</strong> Mereset seluruh state aplikasi dan mengeksekusi ulang fungsi <code>main()</code> dari nol. Digunakan ketika Anda mengubah inisialisasi awal atau struktur class stateful.</span></p>

  <h3 id="sub8_4" class="subbab">8.4 Mode Debug, Profile, dan Release</h3>
  <p>
    Flutter menyediakan tiga target kompilasi: mode <strong>Debug</strong> (mengaktifkan JIT dan pemeriksaan assertion untuk kenyamanan ngoding harian), mode <strong>Profile</strong> (mempertahankan pelacak performa untuk menguji stabilitas 60–120 FPS di Flutter DevTools), serta mode <strong>Release</strong> (mematikan seluruh emulator debugger dan mengaktifkan optimasi biner ARM murni demi performa kecepatan kilat dan konsumsi memori terendah di tangan pengguna).
  </p>


  <!-- ==============================================================
       BAB 9: KONSEP WIDGET
       ============================================================== -->
  <div id="bab9" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 9</div>
    </div>
    <div class="chapter-title-text">Konsep Widget</div>
  </div>

  <p>
    Fondasi utama paradigma Flutter terangkum dalam satu kalimat sakti: <em>"In Flutter, almost everything is a Widget."</em> Memahami bagaimana widget disusun dan diperbarui oleh sistem adalah kunci utama menjadi engineer Flutter yang handal.
  </p>

  <h3 id="sub9_1" class="subbab">9.1 "Everything is a Widget"</h3>
  <p>
    Di Flutter, konsep widget tidak hanya berlaku untuk komponen kasat mata seperti tombol teks atau gambar. Properti tak kasat mata seperti jarak bantalan (<code>Padding</code>), tata letak penengah (<code>Center</code>), hingga konfigurasi tema (<code>Theme</code>) dan pendeteksi gestur (<code>GestureDetector</code>) semuanya adalah widget. Antarmuka aplikasi Anda dibangun selayaknya merangkai balok Lego: balok-balok kecil disusun di dalam balok yang lebih besar hingga membentuk layar aplikasi yang utuh dan indah.
  </p>

  <h3 id="sub9_2" class="subbab">9.2 StatelessWidget vs StatefulWidget</h3>
  <p>
    Seluruh komponen antarmuka terbagi menjadi dua kategori fundamental:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>StatelessWidget:</strong> Widget statis yang sifatnya kekal (*immutable*). Sekali digambar di layar, widget ini tidak pernah mengubah tampilannya sendiri berdasarkan interaksi data pengguna (contoh: teks judul, ikon navigasi, kartu informasi statis).</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>StatefulWidget:</strong> Widget dinamis yang memiliki data pendamping (*State object*) yang dapat berubah sewaktu-waktu saat aplikasi berjalan. Pemanggilan metode <code>setState()</code> akan memicu Flutter untuk menggambar ulang (*rebuild*) antarmuka tersebut (contoh: kotak centang checklist, sakelar toggle tema gelap, slider nilai).</span></p>

  <h3 id="sub9_3" class="subbab">9.3 BuildContext dan Pohon Widget</h3>
  <p>
    Objek <code>BuildContext</code> adalah kartu identitas atau alamat referensi lokasi suatu widget di dalam hierarki Pohon Widget (*Widget Tree*). Melalui konteks ini, sebuah widget anak dapat "melihat ke atas" untuk meminta informasi global dari leluhurnya, seperti ukuran lebar layar perangkat via <code>MediaQuery.of(context)</code> atau skema warna tema via <code>Theme.of(context)</code>.
  </p>

  <h3 id="sub9_4" class="subbab">9.4 Widget, Element, dan RenderObject</h3>
  <p>
    Di balik layar, Flutter memisahkan tugas komputasi menjadi tiga pohon paralel yang sangat efisien:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Widget Tree:</strong> Cetak biru (*blueprint*) deklaratif yang sangat ringan dan sering dibuat ulang.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Element Tree:</strong> Objek manajer di memori yang mengelola siklus hidup dan mencocokkan widget dengan representasi aslinya.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>RenderObject Tree:</strong> Objek komputasi berat yang menghitung ukuran presisi (geometri) dan melukis piksel di GPU. Karena Element Tree cerdas, RenderObject jarang dihancurkan ulang sehingga aplikasi berjalan sangat mulus.</span></p>

  <h3 id="sub9_5" class="subbab">9.5 Latihan: Merakit Widget Kustom Reusable</h3>
  <p class="no-indent">
    Mari kita buat komponen antarmuka mandiri (*reusable widget*) berupa kartu tanda pengenal magang yang menerima parameter nama lengkap dan divisi kerja. Komponen ini dapat dipanggil berulang kali di berbagai halaman aplikasi:
  </p>

  <pre class="code-block"><span class="kwd">class</span> <span class="cls">KartuIdentitasMagang</span> <span class="kwd">extends</span> <span class="cls">StatelessWidget</span> {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">String</span> namaLengkap, divisiKerja;
<span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">KartuIdentitasMagang</span>({
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">super</span>.key,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">required</span> <span class="kwd">this</span>.namaLengkap,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">required</span> <span class="kwd">this</span>.divisiKerja,
<span class="guide">┆ </span>});
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="ann">@override</span>
<span class="guide">┆ </span><span class="cls">Widget</span> build(<span class="cls">BuildContext</span> context) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">Container</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>padding: <span class="kwd">const</span> <span class="cls">EdgeInsets</span>.all(<span class="num">14</span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>decoration: <span class="cls">BoxDecoration</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>color: <span class="cls">Colors</span>.white,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>borderRadius: <span class="cls">BorderRadius</span>.circular(<span class="num">12</span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>boxShadow: <span class="kwd">const</span> [<span class="cls">BoxShadow</span>(color: <span class="cls">Colors</span>.black12, blurRadius: <span class="num">6</span>)],
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="cls">Column</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>crossAxisAlignment: <span class="cls">CrossAxisAlignment</span>.start,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>children: [
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="cls">Text</span>(namaLengkap, style: <span class="kwd">const</span> <span class="cls">TextStyle</span>(fontSize: <span class="num">15</span>, fontWeight: <span class="cls">FontWeight</span>.bold)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="cls">Text</span>(divisiKerja, style: <span class="kwd">const</span> <span class="cls">TextStyle</span>(color: <span class="cls">Colors</span>.blueGrey, fontSize: <span class="num">13</span>)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>],
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span>);
<span class="guide">┆ </span>}
}</pre>

  <p class="no-indent">
    <strong>Bedah Konsep Dasar untuk Pemula:</strong>
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Apa itu @override?</strong> Di konsep Object-Oriented Programming (OOP) Dart, kelas <code>KartuIdentitasMagang</code> mewarisi (*extends*) kelas <code>StatelessWidget</code>. Kelas induk sudah memiliki definisi metode <code>build()</code> dasar, namun kelas turunan kita wajib menimpa (*override*) metode tersebut untuk memberikan bentuk tampilan kustom kita sendiri. Anotasi <code>@override</code> menjaga Anda dari kesalahan pengetikan (*typo*); jika Anda salah mengetik nama metode menjadi <code>biuld</code>, compiler Dart akan langsung memberi peringatan error.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Apa fungsi super.key?</strong> Konstruktor menggunakan sintaks <code>super.key</code> untuk meneruskan kunci unik (*Key*) ke konstruktor kelas induk <code>Widget</code>. Kunci ini menjadi nomor identitas bagi Flutter Engine untuk melacak posisi dan mempertahankan state widget di pohon elemen saat terjadi pergeseran susunan.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Mengapa required this.namaLengkap?</strong> Parameter diapit kurung kurawal <code>{}</code> menandakan *named parameter*. Kata kunci <code>required</code> mewajibkan pemanggil menyuplai nilai sehingga variabel tidak akan pernah bernilai null. Sintaks ringkas <code>this.namaLengkap</code> otomatis mengisi variabel properti kelas tanpa perlu menulis kode penugasan manual yang berulang.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Perbedaan final vs const:</strong> Variabel <code>final</code> nilainya ditetapkan sekali saat aplikasi berjalan (*runtime*), seperti data kiriman pengguna. Sedangkan <code>const</code> adalah konstanta waktu kompilasi (*compile-time*) yang dibekukan di memori. Membubuhkan <code>const</code> pada widget statis (seperti <code>const EdgeInsets.all(14)</code>) sangat menghemat memori karena Flutter tidak perlu membuat objek baru saat layar di-rebuild!</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span><strong>Fungsi build(BuildContext context):</strong> Fungsi utama yang dipanggil mesin Flutter untuk menggambar antarmuka. Mengembalikan objek <code>Widget</code>, dan parameter <code>context</code> adalah alamat lokasi widget di hierarki pohon yang dipakai untuk membaca ukuran layar atau tema global.</span></p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/preview_kartu_magang.png" alt="Preview Kartu Identitas Magang" style="max-height: 90pt;">
    <div class="book-caption">GAMBAR : Hasil tampilan antarmuka Kartu Identitas Magang dengan sudut melengkung, badge divisi, dan bayangan lembut.</div>
  </div>


  <!-- ==============================================================
       BAB 10: LAYOUT DASAR
       ============================================================== -->
  <div id="bab10" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 10</div>
    </div>
    <div class="chapter-title-text">Layout Dasar</div>
  </div>

  <p>
    Menata tata letak visual di Flutter berlandaskan pada pemahaman sistem koordinat dimensi: susunan linier satu dimensi (Row & Column) dan susunan tumpukan tiga dimensi pada sumbu Z (Stack).
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab3_row_column.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab3_row_column.jpg'" alt="Tata Letak Row dan Column">
    <div class="book-caption">GAMBAR : Tata letak 1 dimensi: Komparasi sumbu utama Row (horizontal) vs Column (vertikal) serta pencegahan garis belang overflow dengan Expanded.</div>
  </div>

  <h3 id="sub10_1" class="subbab">10.1 Container, Padding, Margin, SizedBox</h3>
  <p>
    <code>Container</code> adalah pisau lipat serbaguna di Flutter yang mengimplementasikan model kotak (*Box Model*). Container dapat mengatur margin luar, border garis tepi, padding dinding dalam, ukuran lebar/tinggi, hingga dekorasi gradien warna yang rumit. Namun, jika Anda hanya membutuhkan ruang jarak kosong tanpa dekorasi warna, sangat disarankan menggunakan <code>SizedBox(width: 12)</code> atau <code>SizedBox(height: 16)</code> karena jauh lebih ringan di memori.
  </p>

  <h3 id="sub10_2" class="subbab">10.2 Row, Column, MainAxis, dan CrossAxis</h3>
  <p>
    Untuk menyusun banyak widget anak secara sejajar, kita menggunakan dua pilar utama:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Row:</strong> Menyusun anak ke arah mendatar (horizontal). Sumbu utamanya (*MainAxisAlignment*) bergerak dari kiri ke kanan, dan sumbu silangnya (*CrossAxisAlignment*) dari atas ke bawah.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Column:</strong> Menyusun anak ke arah tegak (vertikal). Sumbu utamanya bergerak dari atas ke bawah, dan sumbu silangnya bergerak dari kiri ke kanan.</span></p>

  <h3 id="sub10_3" class="subbab">10.3 Expanded, Flexible, dan Spacer</h3>
  <p>
    Secara bawaan, Row dan Column memberi ruang kepada anak sesuai ukuran aslinya. Namun, jika sebuah teks deskripsi sangat panjang, ia akan menabrak batas layar ponsel dan memunculkan garis belang kuning-hitam yang menandakan terjadinya error *overflow*. Membungkus widget teks dengan <code>Expanded</code> memaksa anak tersebut melipat barisnya (*wrap*) dan mengisi sisa ruang yang tersedia secara proporsional. Adapun <code>Spacer()</code> berfungsi mendorong elemen ke tepi layar yang berlawanan.
  </p>

  <h3 id="sub10_4" class="subbab">10.4 Stack dan Positioned Sumbu Z</h3>
  <p>
    Bagaimana jika kita ingin menempatkan lencana diskon persis di atas pojok kanan foto produk? Di sinilah widget <code>Stack</code> digunakan. Stack menumpuk widget anak dari belakang ke depan pada sumbu kedalaman Z. Dipadukan dengan widget <code>Positioned(top: 8, right: 8, child: Badge())</code>, Anda memiliki kebebasan mutlak menaruh elemen di koordinat mana pun di atas lapisan dasar.
  </p>

  <h3 id="sub10_5" class="subbab">10.5 Menjinakkan Error RenderFlex Overflow</h3>
  <p>
    Dua solusi emas mengatasi error overflow yang paling sering ditemui:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Overflow Horizontal di Row:</strong> Selalu bungkus teks panjang dengan widget <code>Expanded</code> atau <code>Flexible</code>.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Overflow Vertikal saat Keyboard Muncul:</strong> Saat pengguna mengetik di kotak input formulir, keyboard lunak akan mengurangi tinggi layar. Bungkus widget Column utama dengan <code>SingleChildScrollView</code> agar layar dapat digulir ke atas secara alami.</span></p>

  <h3 id="sub10_6" class="subbab">10.6 Latihan: Membangun Kartu Profil Profesional</h3>
  <p class="no-indent">
    Mari kita buat kartu profil profesional yang memadukan Card, Padding, Row, Column, dan Expanded bergaris pandu:
  </p>
  <pre class="code-block"><span class="cls">Widget</span> bangunKartuProfil(<span class="cls">String</span> nama, <span class="cls">String</span> role) {
<span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">Card</span>(
<span class="guide">┆ </span><span class="guide">┆ </span>elevation: <span class="num">2</span>,
<span class="guide">┆ </span><span class="guide">┆ </span>shape: <span class="cls">RoundedRectangleBorder</span>(borderRadius: <span class="cls">BorderRadius</span>.circular(<span class="num">14</span>)),
<span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="cls">Padding</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>padding: <span class="kwd">const</span> <span class="cls">EdgeInsets</span>.symmetric(horizontal: <span class="num">16</span>, vertical: <span class="num">12</span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="cls">Row</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>children: [
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">CircleAvatar</span>(radius: <span class="num">24</span>, child: <span class="cls">Icon</span>(<span class="cls">Icons</span>.person)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">SizedBox</span>(width: <span class="num">14</span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="cls">Expanded</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="cls">Column</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>crossAxisAlignment: <span class="cls">CrossAxisAlignment</span>.start,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>children: [
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="cls">Text</span>(nama, style: <span class="kwd">const</span> <span class="cls">TextStyle</span>(fontWeight: <span class="cls">FontWeight</span>.bold, fontSize: <span class="num">15</span>)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="cls">Text</span>(role, style: <span class="kwd">const</span> <span class="cls">TextStyle</span>(color: <span class="cls">Colors</span>.grey, fontSize: <span class="num">13</span>)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>],
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">Icon</span>(<span class="cls">Icons</span>.chevron_right, color: <span class="cls">Colors</span>.blueGrey),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>],
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span>);
}</pre>
  <p>
    Widget <code>Card</code> memberikan elevasi bayangan halus. <code>CircleAvatar</code> menampilkan avatar bulat di sisi kiri, <code>Expanded</code> menjamin teks nama dan jabatan mengambil ruang tengah tanpa menabrak ikon panah <code>chevron_right</code> di sisi kanan.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/preview_kartu_profil.png" alt="Preview Kartu Profil Pengguna" style="max-height: 90pt;">
    <div class="book-caption">GAMBAR : Hasil render antarmuka Kartu Profil Pengguna memadukan tata letak horizontal Row dan vertikal Column.</div>
  </div>


  <!-- ==============================================================
       BAB 11: WIDGET UMUM
       ============================================================== -->
  <div id="bab11" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 11</div>
    </div>
    <div class="chapter-title-text">Widget Umum</div>
  </div>

  <p>
    Bab ini menyajikan katalog widget antarmuka penting yang menjadi blok pembangun aplikasi mobile komersial sehari-hari.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab5_listview_virtualization.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab5_listview_virtualization.jpg'" alt="Virtualisasi ListView">
    <div class="book-caption">GAMBAR : Efisiensi memori: Column statis yang membebani RAM vs virtualisasi ListView.builder yang memuat data secara cerdas saat bergulir.</div>
  </div>

  <h3 id="sub11_1" class="subbab">11.1 Text, TextStyle, dan Hirarki Tipografi</h3>
  <p>
    Widget <code>Text</code> menampilkan untaian teks dengan konfigurasi <code>style: TextStyle(...)</code>. Parameter pentingnya mencakup <code>fontSize</code> (ukuran huruf), <code>fontWeight</code> (ketebalan font seperti bold/medium), serta <code>color</code> untuk menjaga kontras teks terhadap latar belakang.
  </p>

  <h3 id="sub11_2" class="subbab">11.2 Image Aset Lokal dan Jaringan</h3>
  <p>
    Untuk memuat gambar lokal bawaan aplikasi (seperti logo atau ilustrasi onboarding), gunakan konstruktor <code>Image.asset('assets/images/logo.png')</code> setelah mendaftarkannya di pubspec.yaml. Untuk gambar dinamis dari server internet (seperti foto profil pengguna atau katalog produk), gunakan <code>Image.network('https://...')</code>.
  </p>

  <h3 id="sub11_3" class="subbab">11.3 Icon, IconButton, dan Ragam Tombol</h3>
  <p>
    Flutter menyertakan ribuan ikon resmi Material Design melalui kelas <code>Icons</code> (misalnya <code>Icons.shopping_cart</code>). Tombol aksi utama umumnya menggunakan <code>ElevatedButton</code> (berlatar warna solid menonjol), tombol sekunder memakai <code>OutlinedButton</code> (bergaris tepi transparan), dan tautan aksi teks menggunakan <code>TextButton</code>.
  </p>

  <h3 id="sub11_4" class="subbab">11.4 TextField dan TextEditingController</h3>
  <p>
    Untuk menangkap input dari keyboard pengguna, kita menggunakan widget <code>TextField</code>. Agar kita dapat membaca nilai teks yang sedang diketik atau mengosongkan kotak input setelah data dikirim, kita menghubungkannya dengan objek <code>TextEditingController</code>.
  </p>

  <h3 id="sub11_5" class="subbab">11.5 Virtualisasi: ListView.builder & GridView</h3>
  <p>
    Bayangkan aplikasi Anda memiliki 10.000 data produk. Jika Anda menampilkannya menggunakan widget <code>Column</code>, sistem operasi akan mencoba merender seluruh 10.000 elemen sekaligus ke memori RAM, yang seketika menyebabkan ponsel kehabisan memori (*out of memory*).
  </p>
  <p>
    Solusi standar industri adalah menerapkan <strong>virtualisasi daftar</strong> menggunakan <code>ListView.builder</code> atau <code>GridView.builder</code>. Mekanisme ini hanya membuat widget yang sedang tampak di layar pengguna; saat pengguna menggulir ke bawah, elemen yang keluar layar dihancurkan dari memori dan digantikan oleh elemen baru yang masuk.
  </p>

  <h3 id="sub11_6" class="subbab">11.6 Card, ListTile, dan Divider</h3>
  <p>
    <code>ListTile</code> adalah pola baris standar yang memiliki slot ikon pembuka (<code>leading</code>), judul utama (<code>title</code>), teks keterangan tambahan (<code>subtitle</code>), serta tombol aksi penutup (<code>trailing</code>). Komponen ini sangat ideal dipakai bersama <code>Card</code> untuk membangun daftar menu pengaturan atau notifikasi.
  </p>


  <!-- ==============================================================
       BAB 12: THEMING DAN MATERIAL DESIGN
       ============================================================== -->
  <div id="bab12" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 12</div>
    </div>
    <div class="chapter-title-text">Theming dan Material Design</div>
  </div>

  <p>
    Aplikasi mobile komersial berkelas memiliki konsistensi identitas visual: skema warna yang harmonis, sudut lengkung tombol yang seragam, serta adaptasi mulus ke preferensi mode gelap (*dark mode*) pengguna.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab6_design_system.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab6_design_system.jpg'" alt="Material Design 3 System" style="max-height: 95pt;">
    <div class="book-caption">GAMBAR : Tiga pilar visual desain: Skala hirarki tipografi, palet warna Material 3, serta penanganan tema otomatis.</div>
  </div>

  <h3 id="sub12_1" class="subbab">12.1 Pengenalan Material Design 3</h3>
  <p>
    Material Design 3 (M3) adalah bahasa desain resmi terbaru dari Google yang menitikberatkan pada ekspresi warna personal (*color tonal palettes*) dan bentuk komponen dinamis bersudut membulat lembut.
  </p>

  <h3 id="sub12_2" class="subbab">12.2 ThemeData, ColorScheme, useMaterial3</h3>
  <p class="no-indent">
    Cukup dengan menetapkan satu warna primer benih (*seed color*), algoritma Flutter akan secara cerdas menghitung 26 turunan warna harmonis untuk latar belakang, kontras tombol, dan teks:
  </p>
  <pre class="code-block"><span class="com">// Mengonfigurasi tema global aplikasi menggunakan sistem Material 3</span>
<span class="cls">MaterialApp</span>(
<span class="guide">┆ </span>theme: <span class="cls">ThemeData</span>(
<span class="guide">┆ </span><span class="guide">┆ </span>useMaterial3: <span class="kwd">true</span>,
<span class="guide">┆ </span><span class="guide">┆ </span>colorScheme: <span class="cls">ColorScheme</span>.fromSeed(seedColor: <span class="kwd">const</span> <span class="cls">Color</span>(<span class="num">0xFF02569B</span>)),
<span class="guide">┆ </span>),
)</pre>
  <p>
    Properti <code>useMaterial3: true</code> mengaktifkan spesifikasi komponen M3. Fungsi <code>ColorScheme.fromSeed</code> menerima kode warna hex (misalnya biru laut <code>0xFF02569B</code>) dan secara otomatis menghasilkan warna turunan seperti <code>primaryContainer</code> dan <code>onPrimary</code>.
  </p>

  <h3 id="sub12_3" class="subbab">12.3 Mode Terang dan Mode Gelap Otomatis</h3>
  <p>
    Di era modern, pengguna mengharapkan aplikasi ramah mata saat malam hari. Sediakan properti <code>theme: ThemeData.light(...)</code> dan <code>darkTheme: ThemeData.dark(...)</code> pada <code>MaterialApp</code>. Sistem operasi ponsel akan mengalihkan gaya visual secara otomatis tanpa membutuhkan kode tambahan.
  </p>

  <h3 id="sub12_4" class="subbab">12.4 Mengakses Tema dengan Theme.of(context)</h3>
  <p>
    Hindari memberikan warna statis seperti <code>Colors.black</code> langsung di dalam widget anak. Selalu gunakan rujukan dinamis <code>Theme.of(context).colorScheme.onSurface</code> agar warna teks secara otomatis berubah menjadi putih bersih ketika mode gelap aktif.
  </p>


  <!-- ==============================================================
       BAB 13: NAVIGASI
       ============================================================== -->
  <div id="bab13" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 13</div>
    </div>
    <div class="chapter-title-text">Navigasi</div>
  </div>

  <p>
    Navigasi di Flutter dikelola menggunakan konsep struktur data tumpukan (*Stack History*). Ketika pengguna berpindah ke halaman baru, halaman tersebut ditumpuk (*push*) ke atas layar; saat tombol kembali ditekan, halaman teratas dibuang (*pop*) untuk menampilkan halaman sebelumnya.
  </p>

  <h3 id="sub13_1" class="subbab">13.1 Navigator 1.0: push() dan pop()</h3>
  <p class="no-indent">
    Untuk melakukan perpindahan halaman imperatif dasar dan kembali ke layar asal, gunakan sintaks berikut:
  </p>
  <pre class="code-block"><span class="com">// 1. Berpindah ke HalamanDetail dengan animasi transisi standar platform</span>
<span class="cls">Navigator</span>.push(
<span class="guide">┆ </span>context,
<span class="guide">┆ </span><span class="cls">MaterialPageRoute</span>(builder: (context) =&gt; <span class="kwd">const</span> <span class="cls">HalamanDetail</span>()),
);

<span class="com">// 2. Menutup halaman aktif dan kembali ke halaman sebelumnya</span>
<span class="cls">Navigator</span>.pop(context);</pre>
  <p>
    Metode <code>Navigator.push</code> menerima rute halaman tujuan yang dibungkus oleh <code>MaterialPageRoute</code> (memberikan animasi geser khas iOS atau animasi memudar khas Android). Metode <code>Navigator.pop(context)</code> menghapus rute teratas dari tumpukan.
  </p>

  <h3 id="sub13_2" class="subbab">13.2 Named Routes dan onGenerateRoute</h3>
  <p>
    Pada aplikasi berskala menengah dengan puluhan layar, mendaftarkan rute berbasis string nama (misalnya <code>'/detail'</code> atau <code>'/profil'</code>) di properti <code>MaterialApp.routes</code> mempermudah modularitas arsitektur kode tim.
  </p>

  <h3 id="sub13_3" class="subbab">13.3 Mengirim dan Mengembalikan Data Antarhalaman</h3>
  <p>
    Data dikirimkan ke halaman baru melalui parameter konstruktor widget tujuan. Untuk mengembalikan data konfirmasi (misalnya nilai boolean Ya/Tidak dari dialog pemilihan), teruskan data tersebut ke dalam parameter kedua metode pop: <code>Navigator.pop(context, true)</code>.
  </p>

  <h3 id="sub13_4" class="subbab">13.4 Navigasi Deklaratif Modern: go_router</h3>
  <p>
    Untuk standar aplikasi industri modern yang juga menargetkan browser web, paket resmi <code>go_router</code> menjadi standar emas. Paket ini mendukung penanganan URL web yang ramah SEO, penguraian parameter rute dinamis (seperti <code>/produk/:id</code>), serta mekanisme pengalihan (*redirect*) otomatis bagi pengguna yang belum terautentikasi login.
  </p>

  <div class="section-summary-title">Ringkasan Bab 8-13:</div>
  <p>
    Fondasi rekayasa Flutter berpijak pada pemahaman mendalam mengenai siklus kompilasi, pohon widget deklaratif, pemilahan sumbu tata letak linier dan bertumpuk, virtualisasi memori ListView, adopsi Material Design 3, serta mekanisme navigasi tumpukan yang tangguh.
  </p>
"""
