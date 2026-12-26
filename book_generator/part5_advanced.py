# -*- coding: utf-8 -*-
"""
Fitur Lanjutan (Bab 21, 22, 23, 24, 25, 26, 27, 28, 29)
"""

def generate_part5():
    return """
  <!-- ==============================================================
       BAB 21: ANIMASI
       ============================================================== -->
  <div id="bab21" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 21</div>
    </div>
    <div class="chapter-title-text">Animasi</div>
  </div>

  <p>
    Sentuhan animasi mikro (*micro-interactions*) adalah pembeda utama antara aplikasi amatir yang kaku dan aplikasi kelas dunia yang menyenangkan saat dioperasikan. Di Flutter, seluruh animasi dieksekusi secara mulus pada kecepatan 60 hingga 120 FPS berkat subsistem grafis yang terintegrasi langsung dengan kartu grafis perangkat (*hardware accelerated*).
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab10_micro_animations.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab10_micro_animations.jpg'" alt="Animasi Mikro dan Hero Widget">
    <div class="book-caption">GAMBAR : Efek animasi transisi Hero widget yang melayang mulus antarlayar tanpa rumus matematika rumit.</div>
  </div>

  <h3 id="sub21_1" class="subbab">21.1 Animasi Implisit: AnimatedContainer</h3>
  <p>
    Bagi pemula, cara termudah membuat animasi adalah menggunakan keluarga widget animasi implisit (*Implicitly Animated Widgets*), seperti <code>AnimatedContainer</code>, <code>AnimatedOpacity</code>, dan <code>AnimatedAlign</code>. Anda tidak perlu menghitung rumus fisika pergerakan; cukup ubah nilai properti (misalnya lebar atau warna) dan tentukan durasinya, maka Flutter akan secara otomatis menginterpolasi perubahan frame demi frame.
  </p>
  <p class="no-indent">
    Berikut adalah contoh pembuatan kotak tombol yang membesar dan berubah warna secara halus saat disentuh pengguna:
  </p>
  <pre class="code-block"><span class="com">// Widget kotak yang menganimasikan ukuran dan warna saat variabel _isExpanded berubah</span>
<span class="cls">AnimatedContainer</span>(
<span class="guide">┆ </span>duration: <span class="kwd">const</span> <span class="cls">Duration</span>(milliseconds: <span class="num">350</span>),
<span class="guide">┆ </span>curve: <span class="cls">Curves</span>.easeInOutCubic,
<span class="guide">┆ </span>width: _isExpanded ? <span class="num">220.0</span> : <span class="num">110.0</span>,
<span class="guide">┆ </span>height: <span class="num">54.0</span>,
<span class="guide">┆ </span>decoration: <span class="cls">BoxDecoration</span>(
<span class="guide">┆ </span><span class="guide">┆ </span>color: _isExpanded ? <span class="kwd">const</span> <span class="cls">Color</span>(<span class="num">0xFF02569B</span>) : <span class="cls">Colors</span>.blueGrey,
<span class="guide">┆ </span><span class="guide">┆ </span>borderRadius: <span class="cls">BorderRadius</span>.circular(_isExpanded ? <span class="num">27.0</span> : <span class="num">8.0</span>),
<span class="guide">┆ </span>),
<span class="guide">┆ </span>child: <span class="cls">Center</span>(
<span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="cls">Text</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>_isExpanded ? <span class="str">'Buka Menu Lengkap'</span> : <span class="str">'Menu'</span>,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>style: <span class="kwd">const</span> <span class="cls">TextStyle</span>(color: <span class="cls">Colors</span>.white, fontWeight: <span class="cls">FontWeight</span>.bold),
<span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span>),
)</pre>
  <p>
    Properti <code>duration</code> menetapkan tempo transisi selama 350 milidetik, sementara kurva <code>Curves.easeInOutCubic</code> menghasilkan akselerasi awal dan perlambatan akhir yang natural. Ketika nilai boolean <code>_isExpanded</code> berganti di dalam <code>setState()</code>, kotak bertransformasi mulus tanpa patah-patah.
  </p>

  <h3 id="sub21_2" class="subbab">21.2 AnimationController, Tween, & Curve</h3>
  <p>
    Untuk koreografi gerakan yang rumit (seperti putaran kipas terus menerus, denyut radar sinyal, atau gerakan bolak-balik), kita menggunakan animasi eksplisit dengan tiga instrumen: <strong>AnimationController</strong> (pengatur waktu detak), <strong>Tween</strong> (rentang nilai awal ke akhir, misal 0.0 ke 1.0), serta <strong>CurvedAnimation</strong> (pemberi ritme lentik gerakan).
  </p>

  <h3 id="sub21_3" class="subbab">21.3 Hero Animation Antarlayar</h3>
  <p>
    Transisi <strong>Hero</strong> adalah salah satu fitur paling memukau di Flutter. Bungkus gambar produk di halaman etalase dengan widget <code>Hero(tag: 'sepatu_id', child: Image(...))</code>, dan bungkus foto yang sama di halaman detail tujuan dengan tag identik. Ketika berpindah halaman, Flutter akan secara otomatis "menerbangkan" foto tersebut melintasi kedua layar dengan animasi skala yang sangat memukau.
  </p>


  <!-- ==============================================================
       BAB 22: GESTURE DAN INTERAKSI
       ============================================================== -->
  <div id="bab22" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 22</div>
    </div>
    <div class="chapter-title-text">Gesture dan Interaksi</div>
  </div>

  <p>
    Layar smartphone adalah media interaksi sentuh fisik yang sangat taktil. Setiap ketukan jempol, usapan mendatar, hingga cubitan zoom harus diterjemahkan menjadi aksi aplikasi yang responsif.
  </p>

  <h3 id="sub22_1" class="subbab">22.1 GestureDetector vs InkWell</h3>
  <p>
    Dua widget utama penangkap sentuhan:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>GestureDetector:</strong> Mendeteksi rentang gestur murni yang sangat lengkap (ketukan tunggal <code>onTap</code>, ketukan ganda <code>onDoubleTap</code>, tekan lama <code>onLongPress</code>, geseran seret <code>onPanUpdate</code>, hingga cubitan zoom <code>onScaleUpdate</code>) tanpa menyertakan efek visual apa pun.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>InkWell:</strong> Menangkap ketukan sekaligus melukis efek riak percikan tinta khas Material Design (*Ripple Ink Splash*). Sangat dianjurkan untuk kartu dan baris daftar agar pengguna menerima kepastian visual bahwa ketukan mereka terdaftar.</span></p>

  <h3 id="sub22_2" class="subbab">22.2 Dismissible (Swipe-to-Delete)</h3>
  <p>
    Pola geser untuk menghapus (*swipe-to-delete*) yang lazim di aplikasi email dapat diwujudkan seketika dengan membungkus elemen daftar menggunakan <code>Dismissible(key: Key(id), onDismissed: ...)</code>. Anda dapat menyematkan latar belakang berwarna merah dengan ikon tempat sampah saat item digeser ke arah kiri.
  </p>

  <h3 id="sub22_3" class="subbab">22.3 RefreshIndicator (Pull-to-Refresh)</h3>
  <p>
    Gestur tarik layar ke bawah untuk memuat data segar (*Pull-to-Refresh*) disediakan secara elegan oleh <code>RefreshIndicator(onRefresh: muatUlangData, child: ListView(...))</code>. Widget ini memutar indikator pemuat di atas daftar hingga fungsi asinkron <code>onRefresh</code> selesai dieksekusi.
  </p>


  <!-- ==============================================================
       BAB 23: CUSTOM PAINTING
       ============================================================== -->
  <div id="bab23" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 23</div>
    </div>
    <div class="chapter-title-text">Custom Painting</div>
  </div>

  <p>
    Terkadang desain UI yang dirancang tim desainer terlalu unik untuk diwujudkan hanya dengan kombinasi baris dan kolom standar. Flutter memberi Anda kebebasan mutlak menjadi "seniman digital" dengan menggambar langsung di kanvas GPU melalui <strong>CustomPaint</strong> dan objek <strong>Canvas</strong>.
  </p>

  <h3 id="sub23_1" class="subbab">23.1 Menggambar di Kanvas GPU dengan CustomPainter</h3>
  <p class="no-indent">
    Untuk melukis bentuk geometri kustom seperti lingkaran garis bergradien pada kanvas 2D, buat kelas yang mewarisi <code>CustomPainter</code>:
  </p>
  <pre class="code-block"><span class="com">// Pelukis kanvas kustom untuk menggambar lingkaran garis di koordinat tengah</span>
<span class="kwd">class</span> <span class="cls">PelukisLingkaranAksen</span> <span class="kwd">extends</span> <span class="cls">CustomPainter</span> {
<span class="guide">┆ </span><span class="ann">@override</span>
<span class="guide">┆ </span><span class="kwd">void</span> paint(<span class="cls">Canvas</span> canvas, <span class="cls">Size</span> size) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">final</span> kuas = <span class="cls">Paint</span>()
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>..color = <span class="kwd">const</span> <span class="cls">Color</span>(<span class="num">0xFF02569B</span>)
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>..strokeWidth = <span class="num">4.0</span>
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>..style = <span class="cls">PaintingStyle</span>.stroke;
<span class="guide">┆ </span><span class="guide">┆ </span>
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">final</span> titikPusat = <span class="cls">Offset</span>(size.width / <span class="num">2</span>, size.height / <span class="num">2</span>);
<span class="guide">┆ </span><span class="guide">┆ </span>canvas.drawCircle(titikPusat, size.width * <span class="num">0.4</span>, kuas);
<span class="guide">┆ </span>}
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="ann">@override</span>
<span class="guide">┆ </span><span class="kwd">bool</span> shouldRepaint(<span class="kwd">covariant</span> <span class="cls">CustomPainter</span> oldDelegate) =&gt; <span class="kwd">false</span>;
}</pre>
  <p>
    Metode <code>paint()</code> menerima objek <code>Canvas</code> sebagai media gambar dan <code>Size</code> sebagai batas area kanvas. Objek <code>Paint()</code> bertindak layaknya kuas lukis (menentukan warna, ketebalan garis, dan gaya isi/garis). Fungsi <code>drawCircle</code> menggambar lingkaran sempurna di titik pusat kanvas.
  </p>

  <h3 id="sub23_2" class="subbab">23.2 Studi Kasus: Diagram Donat Statistik</h3>
  <p>
    Dengan menggabungkan fungsi busur lingkaran <code>canvas.drawArc()</code>, sudut putaran radian, serta variabel data persentase keuangan, Anda dapat merakit diagram donat statistik alokasi anggaran belanja yang memikat tanpa bergantung pada pustaka eksternal pihak ketiga yang berat.
  </p>


  <!-- ==============================================================
       BAB 24: INTEGRASI FITUR PERANGKAT
       ============================================================== -->
  <div id="bab24" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 24</div>
    </div>
    <div class="chapter-title-text">Integrasi Fitur Perangkat</div>
  </div>

  <p>
    Nilai lebih aplikasi mobile terletak pada kemampuannya berinteraksi dengan sensor perangkat keras fisik: mengambil gambar dari lensa kamera, membaca koordinat satelit GPS, hingga getaran motor haptic.
  </p>

  <h3 id="sub24_1" class="subbab">24.1 Izin Aplikasi dengan permission_handler</h3>
  <p>
    Di era regulasi privasi modern, meminta izin akses kamera atau lokasi tidak boleh dilakukan secara borongan saat aplikasi pertama dibuka. Gunakan pustaka <code>permission_handler</code> untuk meminta izin saat fitur tersebut hendak dipakai pengguna (*runtime permissions*), misalnya saat tombol "Ambil Foto Profil" diketuk.
  </p>

  <h3 id="sub24_2" class="subbab">24.2 Kamera & Galeri Foto (image_picker)</h3>
  <p class="no-indent">
    Untuk membuka kamera ponsel dan menangkap foto, gunakan paket <code>image_picker</code>:
  </p>
  <pre class="code-block"><span class="cls">Future</span>&lt;<span class="cls">XFile</span>?&gt; ambilFotoDariKamera() <span class="kwd">async</span> {
<span class="guide">┆ </span><span class="kwd">return</span> <span class="kwd">await</span> <span class="cls">ImagePicker</span>().pickImage(source: <span class="cls">ImageSource</span>.camera, imageQuality: <span class="num">85</span>);
}</pre>
  <p>
    Parameter <code>ImageSource.camera</code> meluncurkan kamera ponsel. Hasil potret dikembalikan sebagai objek <code>XFile</code> yang siap ditampilkan di widget <code>Image.file()</code> atau diunggah ke cloud.
  </p>

  <h3 id="sub24_3" class="subbab">24.3 Geolocation (geolocator) & Notifikasi</h3>
  <p>
    Paket <code>geolocator</code> membaca titik koordinat garis lintang (*latitude*) dan garis bujur (*longitude*) dari satelit GPS ponsel secara akurat untuk menghitung jarak rute ke cabang toko terdekat atau menandai presensi kehadiran pegawai.
  </p>

  <h3 id="sub24_4" class="subbab">24.4 Platform Channels (Panggilan Kotlin/Swift)</h3>
  <p>
    Bagaimana jika ada sensor khusus pabrikan (misalnya pemindai barcode thermal hardware) yang belum memiliki paket di pub.dev? Flutter menyediakan <strong>Platform Channels</strong> berbasis <code>MethodChannel</code>. Mekanisme ini bertindak sebagai kurir pengantar pesan asinkron dua arah antara kode Dart Anda dengan kode native Kotlin di Android dan Swift di iOS.
  </p>


  <!-- ==============================================================
       BAB 25: FIREBASE
       ============================================================== -->
  <div id="bab25" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 25</div>
    </div>
    <div class="chapter-title-text">Firebase</div>
  </div>

  <p>
    Firebase dari Google adalah ekosistem *Backend-as-a-Service* (BaaS) terlengkap yang memungkinkan pengembang membangun aplikasi berskala jutaan pengguna tanpa pusing memikirkan pemeliharaan server fisik dan sistem operasi database.
  </p>

  <h3 id="sub25_1" class="subbab">25.1 Setup Proyek Firebase & FlutterFire CLI</h3>
  <p class="no-indent">
    Konfigurasi Firebase modern dilakukan secara otomatis dalam satu baris perintah menggunakan perkakas FlutterFire CLI:
  </p>
  <pre class="code-block"><span class="com">// Menginstal perkakas CLI Firebase dan mengonfigurasi proyek multi-platform</span>
<span class="kwd">dart</span> <span class="prop">pub</span> <span class="kwd">global</span> <span class="prop">activate</span> flutterfire_cli
<span class="kwd">flutterfire</span> <span class="prop">configure</span></pre>
  <p>
    Perintah ini akan membaca proyek cloud Firebase Anda, membuat berkas <code>firebase_options.dart</code> secara otomatis, dan mengonfigurasi seluruh berkas <code>google-services.json</code> di Android dan <code>GoogleService-Info.plist</code> di iOS tanpa perlu salin-tempel manual.
  </p>

  <h3 id="sub25_2" class="subbab">25.2 Firebase Authentication</h3>
  <p>
    Menyediakan alur pendaftaran dan login yang aman secara instan: otentikasi alamat email dan kata sandi, verifikasi nomor telepon SMS OTP, serta masuk sekali klik menggunakan Akun Google (*Google Sign-In*) dan Apple ID.
  </p>

  <h3 id="sub25_3" class="subbab">25.3 Cloud Firestore Real-Time Database</h3>
  <p>
    Firestore adalah basis data NoSQL berorientasi dokumen di cloud. Keistimewaan utamanya adalah sinkronisasi data real-time: begitu ada entri baru yang disimpan, seluruh pengguna yang sedang membuka aplikasi akan melihat data tersebut terbarui seketika melalui websocket berlatensi rendah.
  </p>

  <h3 id="sub25_4" class="subbab">25.4 Push Notification dengan FCM & Kuota Gratis</h3>
  <p>
    Firebase Cloud Messaging (FCM) adalah infrastruktur pengiriman pesan notifikasi push ke jutaan perangkat Android dan iOS yang disediakan oleh Google secara 100% gratis tanpa batasan kuota pesan.
  </p>


  <!-- ==============================================================
       BAB 26: INTERNASIONALISASI DAN AKSESIBILITAS
       ============================================================== -->
  <div id="bab26" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 26</div>
    </div>
    <div class="chapter-title-text">Internasionalisasi dan Aksesibilitas</div>
  </div>

  <p>
    Aplikasi berstandar global dirancang agar dapat digunakan oleh berbagai bangsa dalam bahasa ibu mereka serta dapat dioperasikan secara mandiri oleh penyandang disabilitas penglihatan.
  </p>

  <h3 id="sub26_1" class="subbab">26.1 Multi-Bahasa dengan ARB & flutter_localizations</h3>
  <p>
    Flutter menggunakan berkas berformat standar industri ARB (*Application Resource Bundle*), seperti <code>app_id.arb</code> untuk Bahasa Indonesia dan <code>app_en.arb</code> untuk Bahasa Inggris. Teks pada antarmuka dipanggil secara dinamis menggunakan sintaks <code>AppLocalizations.of(context)!.pesanSelamatDatang</code>, sehingga bahasa aplikasi langsung menyesuaikan setelan bahasa sistem operasi ponsel pengguna.
  </p>

  <h3 id="sub26_2" class="subbab">26.2 Aksesibilitas Screen Reader & Semantics</h3>
  <p>
    Pengguna tunanetra mengandalkan pembaca layar (*screen reader*) seperti Google TalkBack di Android dan VoiceOver di iPhone. Bungkus ikon atau tombol gambar Anda dengan widget <code>Semantics(label: 'Tombol Keranjang Belanja, berisi 3 barang', child: ...)</code> agar mesin pembaca layar dapat membacakan fungsi tombol tersebut dengan lantang.
  </p>


  <!-- ==============================================================
       BAB 27: PENGUJIAN (TESTING)
       ============================================================== -->
  <div id="bab27" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 27</div>
    </div>
    <div class="chapter-title-text">Pengujian (Testing)</div>
  </div>

  <p>
    Software engineer profesional tidak menguji aplikasi dengan cara mengetuk layar secara manual setiap kali merilis pembaruan. Pengujian otomatis (*automated testing*) adalah asuransi kualitas yang menjamin fitur lama tidak rusak akibat penambahan fitur baru.
  </p>

  <h3 id="sub27_1" class="subbab">27.1 Piramida Pengujian Aplikasi Mobile</h3>
  <p>
    Tiga tingkatan piramida pengujian:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>Unit Test:</strong> Menguji kebenaran algoritma fungsi matematika atau logika bisnis murni di memori tanpa merender antarmuka. Eksekusinya sangat cepat (dalam hitungan milidetik).</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>Widget Test:</strong> Menguji interaksi komponen visual di lingkungan simulasi memori (memastikan tombol merespons ketukan dan teks tertera di layar).</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>Integration Test:</strong> Menguji alur aplikasi utuh dari awal login hingga transaksi akhir di dalam emulator nyata.</span></p>

  <h3 id="sub27_2" class="subbab">27.2 Unit Testing Logika Bisnis</h3>
  <p class="no-indent">
    Berikut adalah contoh penulisan unit test untuk memvalidasi algoritma penghitungan diskon promo belanja:
  </p>
  <pre class="code-block"><span class="com">// Berkas test/unit_test.dart untuk memverifikasi logika pemotongan harga</span>
<span class="kwd">import</span> <span class="str">'package:flutter_test/flutter_test.dart'</span>;

<span class="cls">int</span> hitungHargaDiskon(<span class="cls">int</span> hargaAwal, <span class="cls">int</span> persenDiskon) {
<span class="guide">┆ </span><span class="kwd">return</span> hargaAwal - ((hargaAwal * persenDiskon) ~/ <span class="num">100</span>);
}

<span class="kwd">void</span> main() {
<span class="guide">┆ </span>test(<span class="str">'Penghitungan diskon 20% pada harga Rp 100.000 harus menghasilkan Rp 80.000'</span>, () {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">final</span> hasil = hitungHargaDiskon(<span class="num">100000</span>, <span class="num">20</span>);
<span class="guide">┆ </span><span class="guide">┆ </span>expect(hasil, equals(<span class="num">80000</span>)); <span class="com">// Pernyataan ekspektasi matematis</span>
<span class="guide">┆ </span>});
}</pre>
  <p>
    Fungsi <code>test()</code> membungkus skenario pengujian, dan fungsi <code>expect()</code> membandingkan nilai hasil eksekusi dengan ekspektasi matematis yang seharusnya dicapai.
  </p>

  <h3 id="sub27_3" class="subbab">27.3 Widget Testing Antarmuka</h3>
  <p class="no-indent">
    Untuk menguji bahwa mengetuk FloatingActionButton benar-benar menambah angka counter di layar:
  </p>
  <pre class="code-block"><span class="com">// Berkas test/widget_test.dart untuk menguji interaksi visual tombol counter</span>
testWidgets(<span class="str">'Mengetuk tombol tambah harus mengubah angka counter dari 0 menjadi 1'</span>, (<span class="cls">WidgetTester</span> tester) <span class="kwd">async</span> {
<span class="guide">┆ </span><span class="kwd">await</span> tester.pumpWidget(<span class="kwd">const</span> <span class="cls">MyApp</span>()); <span class="com">// Merender widget di simulasi memori</span>
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Memastikan angka 0 tampil dan angka 1 belum ada</span>
<span class="guide">┆ </span>expect(find.text(<span class="str">'0'</span>), findsOneWidget);
<span class="guide">┆ </span>expect(find.text(<span class="str">'1'</span>), findsNothing);
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Menyimulasikan ketukan jari pada tombol aksi</span>
<span class="guide">┆ </span><span class="kwd">await</span> tester.tap(find.byType(<span class="cls">FloatingActionButton</span>));
<span class="guide">┆ </span><span class="kwd">await</span> tester.pump(); <span class="com">// Memicu rendering frame baru</span>
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Memverifikasi angka telah berubah menjadi 1</span>
<span class="guide">┆ </span>expect(find.text(<span class="str">'1'</span>), findsOneWidget);
});</pre>
  <p>
    Objek <code>WidgetTester</code> bertindak sebagai pengguna virtual. Metode <code>tester.pumpWidget()</code> merender pohon antarmuka, <code>tester.tap()</code> menyimulasikan ketukan jari, dan <code>find.text()</code> memverifikasi teks yang muncul di layar.
  </p>

  <h3 id="sub27_4" class="subbab">27.4 Integration Testing & Mocking</h3>
  <p>
    Gunakan pustaka <code>mocktail</code> untuk membuat objek tiruan (*mock objects*) saat menguji fitur yang membutuhkan API backend, sehingga pengujian otomatis dapat berjalan konsisten tanpa dipengaruhi oleh koneksi server sungguhan.
  </p>


  <!-- ==============================================================
       BAB 28: PERFORMA DAN DEBUGGING
       ============================================================== -->
  <div id="bab28" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 28</div>
    </div>
    <div class="chapter-title-text">Performa dan Debugging</div>
  </div>

  <p>
    Layar smartphone modern memperbarui tampilannya setiap 16 milidetik (untuk layar 60 Hz) atau 8 milidetik (untuk layar 120 Hz). Jika proses komputasi kode Anda melebihi batas waktu tersebut, frame layar akan terlewati (*dropped frame*) dan memicu efek visual patah-patah (*jank*).
  </p>

  <h3 id="sub28_1" class="subbab">28.1 Flutter DevTools: Inspector & Memory</h3>
  <p>
    Ketik pintasan <code>Ctrl + Shift + P</code> di VS Code dan pilih <strong>Flutter: Open DevTools</strong>. Panel berbasis browser ini menyediakan <strong>Widget Inspector</strong> untuk memeriksa hierarki visual dan mengubah tata letak secara langsung, <strong>Performance View</strong> untuk melacak penyebab frame drop pada diagram *Flame Chart*, serta <strong>Memory Profiler</strong> untuk memburu objek bocor yang lupa dibersihkan dari RAM.
  </p>

  <h3 id="sub28_2" class="subbab">28.2 Strategi Optimasi Anti-Rebuild</h3>
  <p class="no-indent">
    Tiga hukum emas menjaga kestabilan animasi 120 FPS:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span>Sematkan konstruktor <code>const</code> pada setiap widget statis agar Flutter melewati proses rebuild objek tersebut.</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span>Pecah widget besar menjadi widget-widget kecil mandiri, sehingga pemanggilan <code>setState()</code> hanya menggambar ulang widget kecil bersangkutan tanpa menyentuh seluruh halaman.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span>Jangan pernah mengeksekusi operasi komputasi berat (seperti memfilter atau mengurutkan 1.000 data) di dalam tubuh metode <code>build()</code>. Lakukan komputasi tersebut di luar metode build.</span></p>

  <h3 id="sub28_3" class="subbab">28.3 Debugging Breakpoints di VS Code</h3>
  <p>
    Klik pada celah di samping nomor baris kode di VS Code untuk menaruh titik henti (*breakpoint*). Ketika aplikasi dijalankan dalam mode Debug dan alur eksekusi mencapai baris tersebut, aplikasi akan terjeda seketika. Anda dapat memeriksa nilai variabel lokal, memantau *call stack*, serta melangkahi kode baris demi baris menggunakan tombol *Step Over* (F10).
  </p>


  <!-- ==============================================================
       BAB 29: KONFIGURASI LINGKUNGAN DAN FLAVOR
       ============================================================== -->
  <div id="bab29" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 29</div>
    </div>
    <div class="chapter-title-text">Konfigurasi Lingkungan dan Flavor</div>
  </div>

  <p>
    Aplikasi komersial profesional tidak pernah menghubungkan kode pengembangan (*development*) langsung ke database produksi pelanggan (*production*). Kita memisahkan lingkungan uji coba menggunakan mekanisme <strong>Build Flavor</strong>.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab9_responsive_layout.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab9_responsive_layout.jpg'" alt="Layout Responsif Multi Perangkat" style="max-height: 65pt;">
    <div class="book-caption">GAMBAR : Tata letak responsif dan adaptif yang menyesuaikan lingkungan perangkat dari ponsel cerdas hingga tablet.</div>
  </div>

  <h3 id="sub29_1" class="subbab">29.1 Memisahkan Dev, Staging, dan Prod</h3>
  <p>
    Flavor <strong>Development</strong> terhubung ke server lokal (localhost), Flavor <strong>Staging</strong> untuk pengujian tim QA di server replika, dan Flavor <strong>Production</strong> terhubung langsung ke basis data live nasabah resmi.
  </p>

  <h3 id="sub29_2" class="subbab">29.2 Konfigurasi Flavor di Android & iOS</h3>
  <p>
    Dengan mengatur <code>flavorDimensions</code> dan <code>productFlavors</code> di <code>build.gradle</code> Android dan skema Xcode, Anda dapat mengompilasi APK dev dan APK produksi berdampingan di satu smartphone tanpa saling menimpa.
  </p>

  <h3 id="sub29_3" class="subbab">29.3 Mengamankan Kunci API dengan .env</h3>
  <p>
    Jangan simpan API Key rahasia di Git! Gunakan parameter <code>--dart-define=API_KEY=xxx</code> saat build atau kelola via berkas <code>.env</code> terisolasi.
  </p>

  <div class="section-summary-title">Ringkasan Bab 21-29:</div>
  <p>
    Fitur lanjutan mencakup animasi mikro 120 FPS, kustomisasi kanvas GPU, integrasi sensor hardware, layanan cloud Firebase, pengujian otomatis, serta arsitektur build flavor industri yang aman.
  </p>
"""
