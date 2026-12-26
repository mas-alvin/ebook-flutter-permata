# -*- coding: utf-8 -*-
"""
Rilis Aplikasi (Bab 30 & Bab 31)
"""

def generate_part6():
    return """
  <!-- ==============================================================
       BAB 30: PERSIAPAN RILIS ANDROID
       ============================================================== -->
  <div id="bab30" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 30</div>
    </div>
    <div class="chapter-title-text">Persiapan Rilis Android</div>
  </div>

  <p>
    Setelah seluruh fitur aplikasi selesai dikembangkan dan diuji, tahap puncak yang sangat menentukan adalah mempersiapkan biner rilis resmi. Sebelum aplikasi dapat didistribusikan ke publik, ada serangkaian prosedur legalitas kriptografi dan penjenamaan visual yang wajib dikonfigurasi secara presisi.
  </p>

  <h3 id="sub30_1" class="subbab">30.1 Konfigurasi ApplicationId & App Name</h3>
  <p>
    Buka berkas <code>android/app/build.gradle</code>. Ubah nilai bawaan <code>applicationId "com.example.halo_flutter"</code> menjadi nama domain terbalik resmi institusi atau perusahaan Anda, misalnya <code>com.permata.bitego</code>. ID ini adalah tanda pengenal unik global di ekosistem Android dan tidak dapat diubah setelah aplikasi dipublikasikan. Selanjutnya, tentukan nama tampilan aplikasi pada layar utama ponsel melalui berkas <code>android/app/src/main/AndroidManifest.xml</code> pada atribut <code>android:label="BiteGo Delivery"</code>.
  </p>

  <h3 id="sub30_2" class="subbab">30.2 Pembuatan Keystore Digital Resmi</h3>
  <p>
    Setiap aplikasi Android wajib ditandatangani secara kriptografis menggunakan sertifikat digital (*Keystore*). Berkas Keystore ini bertindak sebagai paspor digital pembuktian kepemilikan Anda. Peringatan paling penting bagi pengembang: simpan berkas sertifikat dan kata sandi keystore ini di tempat yang sangat aman dan terenkripsi; jika berkas ini hilang, Anda tidak akan pernah bisa mengirimkan pembaruan (*update*) aplikasi ke Google Play Store selamanya!
  </p>
  <p class="no-indent">
    Untuk membuat berkas sertifikat rilis digital, jalankan perkakas baris perintah <code>keytool</code> bawaan Java Development Kit:
  </p>
  <pre class="code-block"><span class="com">// Menghasilkan berkas keystore RSA 2048-bit resmi yang berlaku selama 27 tahun</span>
<span class="kwd">keytool</span> <span class="ann">-genkey</span> <span class="ann">-v</span> <span class="prop">-keystore</span> ~/upload-keystore.jks <span class="prop">-keyalg</span> RSA <span class="prop">-keysize</span> <span class="num">2048</span> <span class="prop">-validity</span> <span class="num">10000</span> <span class="prop">-alias</span> upload</pre>
  <p>
    Penjelasan parameter perintah di atas:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><code>-keystore ~/upload-keystore.jks</code>: Menentukan lokasi penyimpanan berkas kunci biner di folder home.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>-keyalg RSA -keysize 2048</code>: Menggunakan standar algoritma enkripsi asimetris RSA dengan panjang kunci 2048-bit yang sangat aman.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>-validity 10000</code>: Masa berlaku sertifikat selama 10.000 hari (sekitar 27 tahun), melampaui batas minimal 25 tahun yang disyaratkan Google Play.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>-alias upload</code>: Nama alias identitas kunci yang akan dirujuk di konfigurasi Gradle.</span></p>

  <h3 id="sub30_3" class="subbab">30.3 Ikon Peluncur & Splash Screen</h3>
  <p>
    Gunakan paket populer <code>flutter_launcher_icons</code> pada <code>pubspec.yaml</code>. Cukup sediakan satu berkas gambar logo beresolusi 1024×1024 piksel, maka pustaka ini akan secara otomatis memotong dan menyusun puluhan variasi ikon mipmap native (hdpi, xhdpi, xxhdpi, hingga format Adaptive Icon Android) dalam hitungan detik.
  </p>


  <!-- ==============================================================
       BAB 31: MEMBANGUN DAN MENDISTRIBUSIKAN APLIKASI
       ============================================================== -->
  <div id="bab31" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 31</div>
    </div>
    <div class="chapter-title-text">Membangun dan Mendistribusikan Aplikasi</div>
  </div>

  <p>
    Langkah pamungkas dari rekayasa mobile adalah mengompilasi kode sumber menjadi biner distribusi siap pakai dan mengotomatiskan alur pengiriman ke toko aplikasi.
  </p>

  <h3 id="sub31_1" class="subbab">31.1 Build APK Split-ABI & Android App Bundle (.aab)</h3>
  <p>
    Flutter menyediakan dua format biner distribusi tergantung pada target penerima:
  </p>
  <p>
    <strong>1. Untuk Pengujian Langsung di Ponsel Klien atau Dosen (APK):</strong>
  </p>
  <pre class="code-block"><span class="com">// Mengompilasi berkas APK installer mandiri yang dipecah per arsitektur CPU</span>
<span class="kwd">flutter</span> <span class="prop">build</span> apk <span class="ann">--split-per-abi</span></pre>
  <p>
    Secara bawaan, paket APK generik (*fat APK*) berukuran besar (sekitar 50 MB) karena memuat biner untuk semua jenis prosesor. Parameter <code>--split-per-abi</code> memecah berkas installer menjadi versi spesifik (misalnya <code>arm64-v8a</code> untuk ponsel modern dan <code>armeabi-v7a</code> untuk ponsel lama), sehingga ukuran unduhan APK terpangkas drastis menjadi hanya sekitar 15 MB!
  </p>
  <p>
    <strong>2. Untuk Distribusi Resmi ke Google Play Store (AAB):</strong>
  </p>
  <pre class="code-block"><span class="com">// Mengompilasi format bundel resmi Google Play App Bundle</span>
<span class="kwd">flutter</span> <span class="prop">build</span> appbundle</pre>
  <p>
    Format <strong>Android App Bundle (.aab)</strong> adalah format wajib unggah di Play Store. Google Play akan memanfaatkan bundel ini untuk meracik APK dinamis (*Dynamic Delivery*) yang dikustomisasi khusus sesuai resolusi layar dan arsitektur CPU masing-masing ponsel pengguna.
  </p>

  <h3 id="sub31_2" class="subbab">31.2 Prosedur Rilis di Google Play Console</h3>
  <p class="no-indent">
    Langkah pengunggahan di dasbor Google Play Console:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Buat entri aplikasi baru, tentukan judul resmi, dan lengkapi kuesioner rating konten serta kebijakan privasi data (*Privacy Policy*).</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Buka menu <strong>Release &gt; Production</strong> (atau <em>Internal Testing</em> untuk uji coba terbatas tim QA), lalu unggah berkas biner <code>app-release.aab</code>.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Tuliskan catatan rilis (*Release Notes*) mengenai fitur baru yang dihadirkan, lalu kirim aplikasi untuk ditinjau (*review*) oleh tim kurasi Google.</span></p>

  <h3 id="sub31_3" class="subbab">31.3 Catatan Ekosistem iOS & macOS</h3>
  <p>
    Untuk membangun berkas biner target iPhone (format <code>.ipa</code>), kebijakan keamanan Apple mewajibkan penggunaan komputer dengan sistem operasi macOS fisik, perkakas Xcode terbaru, serta keanggotaan berbayar tahunan pada Apple Developer Program.
  </p>

  <h3 id="sub31_4" class="subbab">31.4 Otomatisasi CI/CD dengan GitHub Actions</h3>
  <p>
    Untuk mengeliminasi proses kompilasi manual yang memakan waktu, integrasikan alur kerja <strong>CI/CD (Continuous Integration / Continuous Deployment)</strong> menggunakan GitHub Actions. Setiap kali Anda melakukan <code>git push</code> ke branch utama (<code>main</code>), server cloud akan secara otomatis menjalankan seluruh unit test, mengompilasi berkas APK rilis, dan mengirimkannya ke Google Play Console secara terprogram.
  </p>

  <div class="section-summary-title">Ringkasan Bab 30-31:</div>
  <p>
    Rilis aplikasi menuntut ketelitian profesional dalam pengisian Application ID, proteksi kunci keystore digital jangka panjang, pemilihan biner Split-ABI dan Android App Bundle yang hemat kuota, serta otomatisasi pengiriman biner melalui alur kerja CI/CD modern.
  </p>
"""
