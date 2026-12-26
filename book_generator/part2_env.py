# -*- coding: utf-8 -*-
"""
Persiapan Lingkungan Pengembangan (Bab 3, 4, 5, 6, 7)
"""

def generate_part2():
    return """
  <!-- ==============================================================
       BAB 3: PERSYARATAN SISTEM
       ============================================================== -->
  <div id="bab3" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 3</div>
    </div>
    <div class="chapter-title-text">Persyaratan Sistem</div>
  </div>

  <p>
    Sebelum kita mengunduh berkas installer yang berukuran ratusan megabita, mari kita pastikan mesin komputermu siap menghadapi proses kompilasi kode mobile. Rekayasa perangkat lunak mobile melibatkan kompilasi berlapis: kompilasi kode Dart, perakitan pustaka native Android melalui Gradle, serta eksekusi emulator virtual yang membutuhkan alokasi sumber daya memadai.
  </p>

  <h3 id="sub3_1" class="subbab">3.1 Spesifikasi Perangkat Keras</h3>
  <p>
    Untuk menjalankan Flutter dengan lancar tanpa hambatan, Anda memerlukan komputer dengan prosesor 64-bit multi-core (minimal Intel Core i3 atau AMD Ryzen 3). Namun, spesifikasi standar industri yang sangat dianjurkan adalah prosesor minimal 4 core 8 thread (seperti Intel Core i5/i7 atau AMD Ryzen 5/7) dengan kapasitas memori RAM minimal 16 GB dan media penyimpanan SSD NVMe berkecepatan tinggi.
  </p>
  <p>
    Mengapa RAM 16 GB sangat dianjurkan? Saat Anda melakukan pengembangan aktif, sistem operasi akan menjalankan Visual Studio Code, Android Studio Emulator (yang mengonsumsi 2–3 GB RAM tersendiri), proses background Gradle Daemon, serta peramban web untuk membaca dokumentasi secara bersamaan. Kapasitas RAM 16 GB menjamin seluruh proses multitasking ini berjalan mulus tanpa terjadi pemadaman paksa (*out of memory*). Selain itu, penggunaan SSD mempercepat proses *indexing* dan kompilasi proyek hingga 5 kali lipat dibandingkan hard disk mekanis (HDD).
  </p>

  <h3 id="sub3_2" class="subbab">3.2 Persyaratan Sistem Windows</h3>
  <p>
    Bagi pengguna sistem operasi Microsoft Windows, pastikan lingkungan kerja memenuhi standar berikut:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Versi Windows:</strong> Windows 10 (64-bit versi 1903 ke atas) atau Windows 11 terbaru.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Virtualisasi Perangkat Keras:</strong> Fitur Intel VT-x atau AMD-V wajib diaktifkan di BIOS/UEFI agar sistem operasi dapat menjalankan Android Emulator. Periksa status ini di Task Manager pada tab Performance &gt; CPU (pastikan tertulis *Virtualization: Enabled*).</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>PowerShell 5.0+ dan Git:</strong> Paket baris perintah bawaan Windows modern yang digunakan Flutter untuk mengunduh dependensi secara otomatis.</span></p>

  <h3 id="sub3_3" class="subbab">3.3 Persyaratan Sistem Linux & KVM</h3>
  <p>
    Linux merupakan platform favorit para rekayasawan perangkat lunak berkat kecepatannya dalam mengeksekusi *build script*. Persyaratan dasarnya meliputi:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Distribusi & Kernel:</strong> Ubuntu 20.04 LTS / 22.04 LTS atau distro turunan modern (Debian, Fedora, Arch) dengan kernel Linux 5.4 ke atas dan pustaka glibc 2.27+.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Akselerasi Kernel-based Virtual Machine (KVM):</strong> Modul virtualisasi kernel Linux wajib aktif agar emulator Android berjalan dengan akselerasi perangkat keras fisik tanpa lag.</span></p>

  <h3 id="sub3_4" class="subbab">3.4 Gambaran Perangkat Lunak Pendukung</h3>
  <p>
    Tiga perkakas utama yang membentuk fondasi ekosistem pengembangan kita adalah:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Git:</strong> Sistem kontrol versi (*version control system*) yang digunakan Flutter SDK untuk memperbarui dirinya sendiri dan mengambil paket dari internet.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Flutter SDK:</strong> Paket komprehensif berisi kompiler Dart, perkakas baris perintah `flutter`, serta pustaka widget inti.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Android Studio & SDK Tools:</strong> Menyediakan kompiler Android (Java/Kotlin), Android SDK Platform, Build-Tools, serta AVD (*Android Virtual Device*) Manager.</span></p>

  <h3 id="sub3_5" class="subbab">3.5 Daftar Periksa (Checklist) Sebelum Mulai</h3>
  <p class="no-indent">
    Sebelum memulai proses instalasi di bab berikutnya, pastikan Anda telah menyiapkan:
  </p>
  <p class="num-item"><span class="n-badge">[✓]</span><span>Koneksi internet stabil berkecepatan cukup untuk mengunduh total paket SDK (~2–4 GB).</span></p>
  <p class="num-item"><span class="n-badge">[✓]</span><span>Hak akses administrator (root / sudo) pada komputer kerja Anda.</span></p>
  <p class="num-item"><span class="n-badge">[✓]</span><span>Ruang hard disk kosong minimal 25 GB pada partisi sistem untuk menyimpan SDK dan emulator.</span></p>

  <div class="section-summary-title">Ringkasan Bab 3:</div>
  <p>
    Kelancaran proses kompilasi aplikasi mobile bergantung langsung pada kesiapan perangkat keras (terutama RAM 16 GB dan SSD) serta pengaktifan virtualisasi hardware di BIOS. Memastikan checklist ini terpenuhi sejak awal akan menghindarkan Anda dari berbagai pesan error misterius saat instalasi.
  </p>


  <!-- ==============================================================
       BAB 4: INSTALASI DI WINDOWS
       ============================================================== -->
  <div id="bab4" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 4</div>
    </div>
    <div class="chapter-title-text">Instalasi di Windows</div>
  </div>

  <p>
    Bab ini menyajikan panduan langkah demi langkah menyiapkan Flutter di Microsoft Windows 10/11 secara profesional, bersih, dan bebas dari konflik perizinan (*permission*).
  </p>

  <h3 id="sub4_1" class="subbab">4.1 Mengaktifkan Developer Mode & Virtualisasi</h3>
  <p>
    Langkah pertama adalah membuka menu <strong>Settings &gt; Privacy & Security &gt; For Developers</strong>, lalu aktifkan tombol <strong>Developer Mode</strong>. Fitur ini mengizinkan Windows membuat tautan simbolik (*symlinks*) yang sangat penting saat mengelola dependensi paket Flutter. Selanjutnya, buka Task Manager (tekan <code>Ctrl + Shift + Esc</code>), pilih tab <strong>Performance</strong>, klik bagian <strong>CPU</strong>, dan pastikan status bertuliskan <strong>Virtualization: Enabled</strong>.
  </p>

  <h3 id="sub4_2" class="subbab">4.2 Memasang Git for Windows</h3>
  <p>
    Kunjungi situs resmi <em>git-scm.com</em> dan unduh installer 64-bit terbaru. Jalankan berkas pemasangan dan pertahankan opsi default yang direkomendasikan, khususnya opsi <em>"Git from the command line and also from 3rd-party software"</em> agar perintah `git` dapat langsung dipanggil dari PowerShell maupun Command Prompt.
  </p>

  <h3 id="sub4_3" class="subbab">4.3 Mengunduh SDK & Path Bebas Spasi</h3>
  <p>
    Unduh paket resmi Flutter SDK Windows (format ZIP) dari <em>docs.flutter.dev</em>. Hal paling krusial yang wajib diperhatikan oleh pengguna Windows: <strong>JANGAN PERNAH mengekstrak Flutter ke folder <code>C:\\Program Files\\</code></strong> atau direktori mana pun yang mengandung karakter spasi atau membutuhkan hak akses administrator khusus untuk menulis file. Karakter spasi akan merusak script build kompilasi C++ internal.
  </p>
  <p>
    Praktik standar industri terbaik adalah membuat direktori baru bernama <code>C:\\src\\</code> langsung di drive utama, lalu mengekstrak arsip ZIP tersebut ke dalamnya sehingga struktur foldernya menjadi <code>C:\\src\\flutter</code>.
  </p>

  <h3 id="sub4_4" class="subbab">4.4 Menambahkan flutter ke Environment PATH</h3>
  <p>
    Agar perintah <code>flutter</code> dapat dijalankan dari terminal mana pun, kita perlu mendaftarkan folder binernya ke sistem:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Ketik kata <strong>"env"</strong> di kotak pencarian Windows, lalu pilih <strong>Edit the system environment variables</strong>.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Klik tombol <strong>Environment Variables...</strong> di bagian bawah jendela System Properties.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Pada bagian <em>User variables</em>, pilih variabel <strong>Path</strong>, lalu klik tombol <strong>Edit</strong>.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span>Klik tombol <strong>New</strong>, lalu ketikkan jalur direktori: <code>C:\\src\\flutter\\bin</code>. Klik <strong>OK</strong> pada semua jendela untuk menyimpan setelan.</span></p>

  <h3 id="sub4_5" class="subbab">4.5 Android Studio, SDK, dan Lisensi</h3>
  <p>
    Unduh dan pasang Android Studio dari <em>developer.android.com</em>. Buka Android Studio, pilih menu <strong>More Actions &gt; SDK Manager</strong>, lalu buka tab <strong>SDK Tools</strong>. Berikan tanda centang pada opsi <strong>Android SDK Command-line Tools (latest)</strong> dan <strong>Android SDK Build-Tools</strong>, kemudian klik tombol <strong>Apply</strong> untuk mengunduhnya.
  </p>
  <p class="no-indent">
    Setelah unduhan selesai, buka jendela PowerShell baru dan jalankan perintah verifikasi lisensi Google berikut:
  </p>
  <pre class="code-block"><span class="com">// Perintah untuk menyetujui seluruh klausul lisensi pengembang Android SDK</span>
<span class="kwd">flutter</span> <span class="prop">doctor</span> <span class="ann">--android-licenses</span></pre>
  <p>
    Perintah ini akan menampilkan serangkaian pasal ketentuan hukum Android SDK. Tekan huruf <code>y</code> (yes) lalu tekan Enter untuk setiap pertanyaan lisensi yang diajukan hingga selesai.
  </p>

  <h3 id="sub4_6" class="subbab">4.6 VS Code, Ekstensi, & Android Emulator</h3>
  <p>
    Buka Visual Studio Code, tekan pintasan <code>Ctrl + Shift + X</code> untuk membuka panel ekstensi, lalu cari dan instal ekstensi resmi bernama <strong>Flutter</strong> (diterbitkan oleh Dart Code). Pemasangan ekstensi ini secara otomatis akan menyertakan ekstensi bahasa Dart.
  </p>
  <p>
    Selanjutnya, buka jendela <strong>Device Manager</strong> di Android Studio untuk membuat satu unit ponsel virtual. Klik <em>Create Device</em>, pilih profil perangkat ponsel populer seperti <strong>Pixel 7</strong>, unduh citra sistem (*system image*) arsitektur <strong>x86_64</strong> dengan versi Android stabil terbaru (misalnya Android 14 / UpsideDownCake), lalu selesaikan wizard pembuatan.
  </p>

  <h3 id="sub4_7" class="subbab">4.7 Evaluasi flutter doctor & Troubleshooting</h3>
  <p class="no-indent">
    Untuk menguji apakah seluruh rangkaian konfigurasi di Windows telah sempurna, buka PowerShell dan ketikkan perintah diagnosis komprehensif berikut:
  </p>
  <pre class="code-block"><span class="com">// Menjalankan diagnosis mendalam seluruh perkakas pengembangan</span>
<span class="kwd">flutter</span> <span class="prop">doctor</span> <span class="ann">-v</span></pre>
  <p>
    Jika seluruh komponen (Flutter SDK, Android toolchain, VS Code, dan Connected device) telah bertanda centang hijau <code>[✓]</code>, berarti stasiun kerja Windows Anda telah 100% siap tempur untuk memulai pemrograman aplikasi mobile.
  </p>


  <!-- ==============================================================
       BAB 5: INSTALASI DI LINUX
       ============================================================== -->
  <div id="bab5" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 5</div>
    </div>
    <div class="chapter-title-text">Instalasi di Linux</div>
  </div>

  <p>
    Sistem operasi Linux (khususnya distro berbasis Ubuntu dan Debian) adalah pilihan favorit bagi pengembang mobile profesional berkat kecepatan eksekusi proses Gradle yang jauh lebih kencang dibandingkan sistem operasi lainnya.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab0_setup_flow.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab0_setup_flow.jpg'" alt="Diagram Alur Instalasi Flutter">
    <div class="book-caption">GAMBAR : Alur sistematis instalasi Flutter di Linux: Dependensi apt, penataan PATH bashrc, akselerasi KVM, dan lisensi Android.</div>
  </div>

  <h3 id="sub5_1" class="subbab">5.1 Persiapan Distribusi & Dependensi Paket</h3>
  <p class="no-indent">
    Buka jendela terminal Linux favorit Anda, perbarui katalog repositori apt, dan instal paket-paket perkakas dasar yang dibutuhkan oleh mesin Flutter:
  </p>
  <pre class="code-block"><span class="com">// Memasang pustaka dasar dan utilitas kompresi yang diwajibkan Flutter di Linux</span>
<span class="kwd">sudo</span> <span class="cls">apt</span> <span class="prop">update</span> &amp;&amp; <span class="kwd">sudo</span> <span class="cls">apt</span> <span class="prop">install</span> <span class="ann">-y</span> curl git unzip xz-utils zip libglu1-mesa</pre>
  <p>
    Paket <code>curl</code> dan <code>git</code> diperlukan untuk mengunduh kode sumber, <code>xz-utils</code> digunakan untuk mengekstrak arsip tarball SDK, dan pustaka <code>libglu1-mesa</code> digunakan oleh emulator grafis OpenGL.
  </p>

  <h3 id="sub5_2" class="subbab">5.2 Memasang Flutter SDK & PATH Environment</h3>
  <p>
    Unduh paket tarball resmi <code>flutter_linux_stable.tar.xz</code> dari situs Flutter. Ekstrak arsip tersebut ke direktori pengembangan di home folder pengguna, misalnya ke direktori <code>~/development/flutter</code>.
  </p>
  <p class="no-indent">
    Untuk mendaftarkan perintah `flutter` ke lingkungan shell bash secara permanen, jalankan dua baris perintah berikut di terminal:
  </p>
  <pre class="code-block"><span class="com">// Menambahkan lokasi direktori bin Flutter ke berkas konfigurasi bashrc</span>
<span class="kwd">echo</span> <span class="str">'export PATH="$HOME/development/flutter/bin:$PATH"'</span> &gt;&gt; ~/.bashrc
<span class="kwd">source</span> ~/.bashrc</pre>
  <p>
    Perintah di atas menyisipkan variabel lingkungan PATH ke dalam berkas <code>~/.bashrc</code>, kemudian memuat ulang konfigurasi shell seketika tanpa perlu menutup terminal.
  </p>

  <h3 id="sub5_3" class="subbab">5.3 Android Studio, SDK, & Akselerasi KVM</h3>
  <p>
    Unduh arsip tarball Android Studio for Linux dari situs resmi developer Android, lalu ekstrak ke direktori <code>/opt/</code> atau folder home Anda. Jalankan script <code>studio.sh</code> dari folder bin-nya untuk menyelesaikan instalasi Android SDK.
  </p>
  <p class="no-indent">
    Agar emulator Android berjalan secepat perangkat fisik di Linux, kita wajib mengaktifkan modul <strong>Kernel-based Virtual Machine (KVM)</strong>:
  </p>
  <pre class="code-block"><span class="com">// Memasang modul virtualisasi KVM dan memberikan hak akses kepada user aktif</span>
<span class="kwd">sudo</span> <span class="cls">apt</span> <span class="prop">install</span> <span class="ann">-y</span> cpu-checker qemu-kvm libvirt-daemon-system
<span class="kwd">sudo</span> <span class="cls">usermod</span> <span class="ann">-aG</span> kvm <span class="kwd">$USER</span></pre>
  <p>
    Perintah <code>usermod -aG kvm $USER</code> memasukkan akun pengguna Anda ke dalam grup sistem KVM. Setelah menjalankan perintah ini, disarankan untuk melakukan *log out* dan *log in* kembali agar perizinan grup langsung aktif.
  </p>

  <h3 id="sub5_4" class="subbab">5.4 Dependensi Desktop Linux & Target Web</h3>
  <p class="no-indent">
    Jika Anda ingin menguji kode aplikasi langsung ke jendela native Linux tanpa membuka emulator Android yang berat, pasang paket kompiler C++ berikut:
  </p>
  <pre class="code-block"><span class="com">// Dependensi kompiler untuk membangun dan menjalankan aplikasi di desktop Linux</span>
<span class="kwd">sudo</span> <span class="cls">apt</span> <span class="prop">install</span> <span class="ann">-y</span> clang cmake ninja-build pkg-config libgtk-3-dev liblzma-dev</pre>
  <p>
    Kompiler <code>clang</code>, build generator <code>cmake</code>, serta pustaka <code>libgtk-3-dev</code> memungkinkan Flutter mengompilasi antarmuka Anda menjadi aplikasi jendela native GTK Linux yang sangat responsif.
  </p>

  <h3 id="sub5_5" class="subbab">5.5 Konfigurasi Editor & flutter doctor</h3>
  <p class="no-indent">
    Kini saatnya melakukan pemeriksaan menyeluruh pada stasiun kerja Linux Anda dengan menjalankan perintah verifikasi:
  </p>
  <pre class="code-block"><span class="com">// Diagnosis komprehensif ekosistem instalasi Linux</span>
<span class="kwd">flutter</span> <span class="prop">doctor</span> <span class="ann">-v</span></pre>
  <p>
    Pastikan seluruh cek bertanda hijau: Flutter SDK terdeteksi di home folder, Android SDK terbaca beserta lisensinya, Google Chrome terpasang untuk pengembangan web, dan toolchain Linux desktop telah siap.
  </p>


  <!-- ==============================================================
       BAB 6: MENYIAPKAN PERANGKAT FISIK DAN EDITOR
       ============================================================== -->
  <div id="bab6" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 6</div>
    </div>
    <div class="chapter-title-text">Menyiapkan Perangkat Fisik dan Editor</div>
  </div>

  <p>
    Meskipun emulator Android sangat praktis, menguji coba aplikasi secara langsung di smartphone Android fisik memberikan dua keuntungan emas: menghemat alokasi memori RAM laptop hingga 3 GB dan memberikan pengalaman nyata terhadap akurasi sentuhan jari pengguna.
  </p>

  <h3 id="sub6_1" class="subbab">6.1 USB Debugging pada Perangkat Android Fisik</h3>
  <p class="no-indent">
    Untuk menghubungkan ponsel Android Anda ke komputer pengembangan, ikuti prosedur resmi berikut:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Buka aplikasi <strong>Settings (Pengaturan) &gt; About Phone (Tentang Ponsel)</strong> di smartphone Anda.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Cari baris bertuliskan <strong>Build Number (Nomor Bentukan)</strong>, lalu ketuk baris tersebut sebanyak <strong>7 kali berturut-turut</strong> hingga muncul pesan notifikasi sistem: <em>"You are now a developer!"</em>.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Kembali ke menu pengaturan utama, buka submenu <strong>Developer Options (Opsi Pengembang)</strong>, lalu geser sakelar <strong>USB Debugging</strong> ke posisi aktif (*On*).</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span>Sambungkan ponsel ke laptop menggunakan kabel data USB. Pada layar ponsel akan muncul kotak dialog otorisasi kunci RSA; berikan tanda centang pada <em>"Always allow from this computer"</em>, lalu tekan tombol <strong>Allow (Izinkan)</strong>.</span></p>

  <h3 id="sub6_2" class="subbab">6.2 Deteksi Perangkat dengan flutter devices</h3>
  <p class="no-indent">
    Untuk memastikan komputer Anda telah berhasil mengenali perangkat fisik yang terhubung, buka terminal dan jalankan:
  </p>
  <pre class="code-block"><span class="com">// Menampilkan daftar seluruh perangkat target yang terhubung dan siap dijalankan</span>
<span class="kwd">flutter</span> <span class="prop">devices</span></pre>
  <p>
    Keluaran perintah ini akan menampilkan nama merk ponsel Anda (misalnya Samsung Galaxy, Xiaomi, atau Google Pixel) beserta ID perangkat dan versi sistem operasi Android yang sedang aktif.
  </p>

  <h3 id="sub6_3" class="subbab">6.3 Konfigurasi VS Code: Ekstensi Wajib & Pemandu Garis Widget</h3>
  <p>
    Visual Studio Code (VS Code) adalah teks editor paling populer di kalangan komunitas Flutter global berkat kecepatannya, konsumsi memori yang ringan, serta ekosistem ekstensi yang sangat kaya. Agar proses penulisan kode terasa nyaman dan tidak melelahkan mata saat kode memanjang ke bawah, Anda wajib memasang 5 ekstensi esensial dan mengaktifkan fitur garis pemandu antarmuka.
  </p>

  <p class="no-indent"><strong>5 Ekstensi Wajib untuk Pengembangan Mobile Flutter:</strong></p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Flutter (Dart-Code):</strong> Ekstensi resmi dari tim Flutter yang menyediakan dukungan Hot Reload, refactoring otomatis (membungkus widget dengan Padding/Row/Column dalam satu klik), integrasi Flutter DevTools, dan panel status emulator.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Dart (Dart-Code):</strong> Menyediakan mesin analisis kode cerdas (*IntelliSense*), auto-completion sintaks, pemeriksaan tipe data, dan perbaikan error instan (*Quick Fix*).</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Error Lens:</strong> Menampilkan pesan error, peringatan (*warning*), dan saran linting secara langsung di ujung baris kode yang bersangkutan dengan warna mencolok tanpa perlu mengarahkan kursor mouse ke garis bawah bergelombang.</span></p>
  <p class="num-item"><span class="n-badge">4.</span><span><strong>Pubspec Assist:</strong> Memungkinkan Anda mencari dan memasang paket pustaka dari pub.dev langsung dari Command Palette editor tanpa repot membuka browser atau menghafal nomor versi paket.</span></p>
  <p class="num-item"><span class="n-badge">5.</span><span><strong>Awesome Flutter Snippets:</strong> Menghadirkan pintasan pengetikan cepat; cukup ketik <code>stless</code> untuk membuat kerangka <code>StatelessWidget</code> atau <code>stful</code> untuk <code>StatefulWidget</code> dalam hitungan detik.</span></p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/vscode_flutter_guides.png" alt="Konfigurasi Visual Studio Code Flutter" style="max-height: 85pt;">
    <div class="book-caption">GAMBAR : Tampilan profesional VS Code dengan fitur Flutter UI Guides, garis vertikal putus-putus penghubung widget, dan pewarnaan kurung bersarang.</div>
  </div>

  <p class="no-indent">
    <strong>Panduan Mengaktifkan Garis Vertikal Putus-Putus Pemandu Pasangan Kurung Widget:</strong><br>
    Dalam Flutter, antarmuka dibentuk dari struktur pohon widget yang bertingkat-tingkat (*deeply nested*). Sebagai contoh, widget <code>Scaffold</code> membungkus <code>SafeArea</code>, di dalamnya ada <code>Column</code>, lalu masing-masing anak dibungkus <code>Container</code>, <code>Padding</code>, dan <code>Row</code>. Ketika pohon widget memanjang puluhan baris ke bawah, programmer pemula sering mengalami kebingungan ("piramida tanda kurung") dan tidak tahu kurung penutup mana yang menjadi pasangan dari widget induk tertentu.
  </p>
  <p>
    Untuk mengatasi masalah tersebut, kita dapat mengaktifkan garis vertikal putus-putus (*dashed indentation guidelines*) yang secara visual menarik garis dari awal pembukaan widget (misalnya <code>Column</code>) hingga kurung penutupnya. Ikuti langkah pengaktifannya:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Tekan pintasan keyboard <code>Ctrl + Shift + P</code> (atau <code>Cmd + Shift + P</code> di macOS) untuk membuka jendela <em>Command Palette</em>.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Ketikkan perintah: <strong>Preferences: Open User Settings (JSON)</strong>, lalu tekan tombol <strong>Enter</strong>.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Tambahkan konfigurasi standar industri berikut ke dalam blok JSON pengaturan Anda:</span></p>

  <pre class="code-block">{
<span class="guide">┆ </span><span class="str">"dart.previewFlutterUiGuides"</span>: <span class="kwd">true</span>,
<span class="guide">┆ </span><span class="str">"editor.guides.bracketPairs"</span>: <span class="kwd">false</span>,
<span class="guide">┆ </span><span class="str">"editor.bracketPairColorization.enabled"</span>: <span class="kwd">true</span>,
<span class="guide">┆ </span><span class="str">"editor.guides.indentation"</span>: <span class="kwd">true</span>,
<span class="guide">┆ </span><span class="str">"dart.closingLabels"</span>: <span class="kwd">true</span>,
<span class="guide">┆ </span><span class="str">"editor.formatOnSave"</span>: <span class="kwd">true</span>
}</pre>

  <p class="num-item"><span class="n-badge">4.</span><span>Simpan berkas konfigurasi (<code>Ctrl + S</code>), lalu tekan <code>Ctrl + Shift + P</code>, ketikkan <strong>Developer: Reload Window</strong>, dan tekan <strong>Enter</strong> agar seluruh pengaturan garis pandu langsung diterapkan secara sempurna di editor.</span></p>

  <p class="num-item"><span class="n-badge">•</span><span><code>dart.previewFlutterUiGuides</code>: Menampilkan garis vertikal dan horizontal putus-putus khusus yang menghubungkan widget induk dengan seluruh widget anak di bawahnya.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>editor.guides.bracketPairs</code>: Disetel ke <code>false</code> agar garis kurung bawaan VS Code dinonaktifkan sehingga tidak bertubrukan (*clash*) atau memicu garis ganda dengan pemandu resmi Flutter UI Guides.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>editor.bracketPairColorization.enabled</code>: Mewarnai tanda kurung yang bersarang dengan kombinasi warna pelangi berbeda sehingga pasangan kurung luar dan kurung dalam mudah dibedakan sekilas.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>dart.closingLabels</code>: Menampilkan teks abu-abu otomatis di ujung kurung penutup (misal <code>// Scaffold</code> atau <code>// Column</code>) sebagai penanda widget penutup.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><code>editor.formatOnSave</code>: Merapikan indentasi secara otomatis setiap kali Anda menekan <code>Ctrl + S</code>, dengan syarat Anda membubuhkan tanda koma (<code>,</code>) di setiap akhir properti widget.</span></p>

  <h3 id="sub6_4" class="subbab">6.4 Android Studio sebagai Editor Pendamping</h3>
  <p>
    Meskipun Anda menulis kode harian di VS Code, Android Studio tetap memiliki peranan vital sebagai editor pendamping. Android Studio menyediakan panel profiler memori perangkat keras native, dasbor pengelolaan emulator AVD (*Android Virtual Device*), serta perkakas penandatanganan sertifikat rilis (*release signing*) yang sangat lengkap.
  </p>


  <!-- ==============================================================
       BAB 7: VERIFIKASI DAN PEMECAHAN MASALAH
       ============================================================== -->
  <div id="bab7" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 7</div>
    </div>
    <div class="chapter-title-text">Verifikasi dan Pemecahan Masalah</div>
  </div>

  <p>
    Setiap engineer profesional pasti pernah menghadapi kendala lingkungan kerja di awal setup. Bab ini menyajikan panduan diagnosis mandiri dan tabel solusi cepat untuk memecahkan kendala yang paling sering ditemui pengembang pemula.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/flutter_doctor_terminal.png" alt="Terminal flutter doctor verbose">
    <div class="book-caption">GAMBAR : Tangkapan layar terminal diagnosis flutter doctor -v yang menunjukkan seluruh komponen sistem terkonfigurasi sempurna [✓].</div>
  </div>

  <h3 id="sub7_1" class="subbab">7.1 Analisa Hasil Diagnosis flutter doctor -v</h3>
  <p>
    Perintah <code>flutter doctor -v</code> memberikan laporan status setiap dependensi secara rinci. Jika terdapat tanda silang merah <code>[✗]</code> atau tanda seru kuning <code>[!]</code>, terminal akan menyertakan instruksi perbaikan yang sangat spesifik tepat di bawah baris masalah tersebut.
  </p>

  <h3 id="sub7_2" class="subbab">7.2 Error Umum Instalasi dan Solusinya</h3>
  <table class="book-table">
    <tr>
      <th>Gejala Masalah</th>
      <th>Akar Penyebab</th>
      <th>Solusi Tepat</th>
    </tr>
    <tr>
      <td><em>cmdline-tools component is missing</em></td>
      <td>Paket baris perintah Android SDK belum dicentang di SDK Manager.</td>
      <td>Buka Android Studio &gt; SDK Manager &gt; SDK Tools &gt; centang Android SDK Command-line Tools &gt; Apply.</td>
    </tr>
    <tr>
      <td><em>Android license status unknown</em></td>
      <td>Lisensi resmi Google belum ditandatangani secara digital di mesin lokal.</td>
      <td>Buka terminal dan jalankan <code>flutter doctor --android-licenses</code>, lalu ketik huruf <code>y</code> untuk semua pasal.</td>
    </tr>
    <tr>
      <td><em>Device unauthorized</em></td>
      <td>Layar smartphone terkunci saat kabel data dihubungkan ke komputer.</td>
      <td>Buka kunci pola/PIN layar ponsel, lalu centang kotak dialog "Selalu izinkan dari komputer ini".</td>
    </tr>
    <tr>
      <td><em>KVM is not available</em> (Linux)</td>
      <td>Modul virtualisasi KVM belum terpasang atau hak user belum terdaftar.</td>
      <td>Jalankan perintah <code>sudo usermod -aG kvm $USER</code>, lalu lakukan restart sesi sistem Linux Anda.</td>
    </tr>
  </table>

  <h3 id="sub7_3" class="subbab">7.3 Kanal Komunitas & Dokumentasi Resmi</h3>
  <p>
    Ketika Anda menemukan kendala yang belum pernah dihadapi sebelumnya, jadikan dokumentasi resmi di <em>docs.flutter.dev</em> sebagai rujukan primer. Selain itu, repositori resmi di <em>github.com/flutter/flutter</em> memuat isu-isu terbaru, dan komunitas lokal seperti Flutter Indonesia di Discord serta Telegram selalu terbuka membantu pengembang pemula dalam berdiskusi.
  </p>

  <div class="section-summary-title">Ringkasan Bab 4-7:</div>
  <p>
    Menyiapkan stasiun tempur Flutter yang kokoh menuntut ketelitian dalam pengaturan variabel PATH bebas spasi, persetujuan lisensi Android SDK, pengaktifan garis bantu visual di VS Code, serta pemanfaatan diagnosis rutin melalui <code>flutter doctor</code>.
  </p>
"""
