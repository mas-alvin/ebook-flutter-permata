# -*- coding: utf-8 -*-
"""
Lampiran Pendukung: Lampiran A, B, C, D, E
Format Rata Tengah Tanpa Kotak Bab (Persis Arahan Pengguna)
"""

def generate_appendices():
    return """
  <!-- ==============================================================
       LAMPIRAN A: GLOSARIUM ISTILAH FLUTTER & DART
       ============================================================== -->
  <div id="lamp_a" class="appendix-header">
    <h2 class="appendix-title">Glosarium Istilah Flutter & Dart</h2>
    <div class="appendix-subtitle">LAMPIRAN A</div>
  </div>

  <table class="book-table">
    <tr>
      <th style="width: 28%;">Istilah</th>
      <th>Penjelasan Ringkas</th>
    </tr>
    <tr>
      <td><strong>Widget</strong></td>
      <td>Elemen pembangun antarmuka deklaratif yang tidak dapat diubah (immutable).</td>
    </tr>
    <tr>
      <td><strong>State</strong></td>
      <td>Informasi atau data yang dapat berubah secara dinamis saat aplikasi berjalan.</td>
    </tr>
    <tr>
      <td><strong>Hot Reload</strong></td>
      <td>Pembaruan kode sumber antarmuka secara instan tanpa kehilangan state variabel.</td>
    </tr>
    <tr>
      <td><strong>Impeller</strong></td>
      <td>Mesin render grafis modern Flutter berbasis Vulkan dan Metal yang membasmi lag animasi.</td>
    </tr>
    <tr>
      <td><strong>BuildContext</strong></td>
      <td>Alamat identitas atau referensi posisi sebuah widget di dalam struktur pohon hierarki.</td>
    </tr>
    <tr>
      <td><strong>AOT Compilation</strong></td>
      <td>Kompilasi kode program menjadi instruksi biner mesin fisik sebelum aplikasi dijalankan.</td>
    </tr>
    <tr>
      <td><strong>JIT Compilation</strong></td>
      <td>Kompilasi kode program secara langsung pada saat eksekusi untuk kemudahan debugging.</td>
    </tr>
    <tr>
      <td><strong>@override</strong></td>
      <td>Anotasi bahasa Dart yang menandai penimpaan metode bawaan dari kelas induk (super class).</td>
    </tr>
    <tr>
      <td><strong>super.key</strong></td>
      <td>Mekanisme penerusan identifier unik ke konstruktor dasar kelas Widget untuk pelacakan elemen.</td>
    </tr>
  </table>


  <!-- ==============================================================
       LAMPIRAN B: CHEAT SHEET PERINTAH TERMINAL
       ============================================================== -->
  <div id="lamp_b" class="appendix-header">
    <h2 class="appendix-title">Cheat Sheet Perintah Terminal</h2>
    <div class="appendix-subtitle">LAMPIRAN B</div>
  </div>

  <table class="book-table">
    <tr>
      <th style="width: 42%;">Perintah Terminal</th>
      <th>Fungsi Utama</th>
    </tr>
    <tr>
      <td><code>flutter doctor -v</code></td>
      <td>Memeriksa diagnosis kelengkapan perkakas SDK dan lisensi.</td>
    </tr>
    <tr>
      <td><code>flutter create nama_proyek</code></td>
      <td>Menginisialisasi kerangka aplikasi baru secara otomatis.</td>
    </tr>
    <tr>
      <td><code>flutter run</code></td>
      <td>Menjalankan aplikasi di emulator atau ponsel fisik yang terhubung.</td>
    </tr>
    <tr>
      <td><code>flutter devices</code></td>
      <td>Menampilkan daftar ponsel atau target browser yang siap dipakai.</td>
    </tr>
    <tr>
      <td><code>flutter pub add nama_paket</code></td>
      <td>Memasang dependensi pihak ketiga dari pub.dev ke pubspec.yaml.</td>
    </tr>
    <tr>
      <td><code>flutter build apk --split-per-abi</code></td>
      <td>Mengompilasi installer APK ringan yang teroptimasi per prosesor.</td>
    </tr>
    <tr>
      <td><code>flutter build appbundle</code></td>
      <td>Mengompilasi paket rilis resmi (.aab) untuk Play Console.</td>
    </tr>
    <tr>
      <td><code>flutter clean</code></td>
      <td>Menghapus cache kompilasi lawas yang berpotensi error.</td>
    </tr>
  </table>


  <!-- ==============================================================
       LAMPIRAN C: KATALOG WIDGET ESENSIAL
       ============================================================== -->
  <div id="lamp_c" class="appendix-header">
    <h2 class="appendix-title">Katalog Widget Esensial</h2>
    <div class="appendix-subtitle">LAMPIRAN C</div>
  </div>

  <table class="book-table">
    <tr>
      <th style="width: 28%;">Nama Widget</th>
      <th>Kategori & Penggunaan</th>
    </tr>
    <tr>
      <td><code>Scaffold</code></td>
      <td>Struktur gedung: AppBar, Body, FAB, BottomNavigationBar.</td>
    </tr>
    <tr>
      <td><code>SafeArea</code></td>
      <td>Pelindung notch kamera dan bilah gestur navigasi ponsel.</td>
    </tr>
    <tr>
      <td><code>Container</code></td>
      <td>Kotak serbaguna dengan margin, padding, border, dan dekorasi gradien.</td>
    </tr>
    <tr>
      <td><code>Row / Column</code></td>
      <td>Tata letak 1D terstandarisasi (horizontal mendatar atau vertikal tegak).</td>
    </tr>
    <tr>
      <td><code>Expanded</code></td>
      <td>Membagi ruang sisa secara proporsional dan melipat teks panjang.</td>
    </tr>
    <tr>
      <td><code>Stack</code></td>
      <td>Tata letak 3D sumbu Z untuk menumpuk badge di atas foto.</td>
    </tr>
    <tr>
      <td><code>ListView.builder</code></td>
      <td>Daftar gulir teroptimasi dengan teknik virtualisasi memori cerdas.</td>
    </tr>
    <tr>
      <td><code>FutureBuilder</code></td>
      <td>Pembangun UI otomatis yang merespons status data asinkron API.</td>
    </tr>
  </table>


  <!-- ==============================================================
       LAMPIRAN D: DIAGNOSIS COMMON ERRORS & SOLUSI
       ============================================================== -->
  <div id="lamp_d" class="appendix-header">
    <h2 class="appendix-title">Diagnosis Common Errors & Solusi</h2>
    <div class="appendix-subtitle">LAMPIRAN D</div>
  </div>

  <table class="book-table">
    <tr>
      <th style="width: 38%;">Pesan Error</th>
      <th>Penyebab & Solusi Rekayasa</th>
    </tr>
    <tr>
      <td><strong>A RenderFlex overflowed by xxx pixels</strong></td>
      <td>Konten melebihi batas layar fisik. Bungkus anak Row dengan <code>Expanded</code> atau bungkus Column dengan <code>SingleChildScrollView</code>.</td>
    </tr>
    <tr>
      <td><strong>setState() called after dispose()</strong></td>
      <td>Operasi asinkron mencoba membarui UI setelah halaman ditutup. Tambahkan <code>if (!mounted) return;</code> sebelum memanggil setState.</td>
    </tr>
    <tr>
      <td><strong>Null check operator used on a null value</strong></td>
      <td>Variabel yang dipaksa tanda seru <code>!</code> ternyata bernilai null. Ganti dengan operator fallback <code>??</code> yang lebih aman.</td>
    </tr>
    <tr>
      <td><strong>Vertical viewport was given unbounded height</strong></td>
      <td>ListView berada di dalam Column tanpa batas tinggi. Bungkus ListView tersebut dengan widget <code>Expanded</code>.</td>
    </tr>
  </table>


  <!-- ==============================================================
       LAMPIRAN E: SUMBER BELAJAR & DOKUMENTASI
       ============================================================== -->
  <div id="lamp_e" class="appendix-header">
    <h2 class="appendix-title">Sumber Belajar & Dokumentasi</h2>
    <div class="appendix-subtitle">LAMPIRAN E</div>
  </div>

  <p class="no-indent">
    Pusat rujukan resmi dan komunitas pengembang yang patut Anda ikuti:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Dokumentasi Resmi Flutter:</strong> <em>https://docs.flutter.dev</em> — Panduan terlengkap API reference dan arsitektur resmi tim Google.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Portal Bahasa Dart:</strong> <em>https://dart.dev</em> — Pelajari evolusi sintaks, null safety, dan pustaka inti Dart.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Katalog Paket Resmi:</strong> <em>https://pub.dev</em> — Temukan puluhan ribu plugin dan paket open source.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>YouTube Flutter Channel:</strong> Seri video mingguan <em>"Widget of the Week"</em> dan <em>"Decoding Flutter"</em>.</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span><strong>Komunitas Flutter Indonesia:</strong> Grup Telegram dan Discord untuk berdiskusi dengan ribuan mobile developer Tanah Air.</span></p>

  <p class="no-indent" style="text-align: center; margin-top: 25pt; font-style: italic; color: #475569;">
    — Akhir dari Buku Panduan: Belajar Flutter dari Nol —<br>
    <em>Selamat Berkarya Menjadi Mobile Engineer Kelas Dunia!</em>
  </p>
"""
