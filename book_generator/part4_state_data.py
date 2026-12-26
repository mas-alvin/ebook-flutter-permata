# -*- coding: utf-8 -*-
"""
State Management dan Pengelolaan Data (Bab 14, 15, 16, 17, 18, 19, 20)
"""

def generate_part4():
    return """
  <!-- ==============================================================
       BAB 14: STATE LOKAL
       ============================================================== -->
  <div id="bab14" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 14</div>
    </div>
    <div class="chapter-title-text">State Lokal</div>
  </div>

  <p>
    Aplikasi mobile modern bukanlah poster digital yang statis. Pengguna mengharapkan interaksi yang hidup: tombol berubah warna saat ditekan, angka keranjang belanja bertambah, dan daftar tugas tercoret saat dicentang. Seluruh dinamika ini digerakkan oleh konsep bernama <strong>State</strong>.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab7_stateful_lifecycle.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab7_stateful_lifecycle.jpg'" alt="StatefulWidget Lifecycle">
    <div class="book-caption">GAMBAR : Siklus hidup StatefulWidget: Inisialisasi awal initState, pembaruan reaktif via setState(), dan pembersihan memori di dispose().</div>
  </div>

  <h3 id="sub14_1" class="subbab">14.1 Konsep State dan Reaktivitas UI</h3>
  <p>
    Secara sederhana, *State* adalah informasi atau data apa pun yang ada di memori aplikasi dan perubahannya harus langsung tercermin pada tampilan antarmuka pengguna. Di Flutter, hubungan antara antarmuka dan data dinyatakan dalam rumus deklaratif: <code>UI = f(State)</code>. Artinya, tampilan layar adalah fungsi murni dari data yang sedang aktif. Anda tidak perlu mengubah teks di layar secara manual seperti di DOM web konvensional; Anda cukup memperbarui datanya, dan Flutter akan secara otomatis melukis ulang bagian layar yang terdampak.
  </p>

  <h3 id="sub14_2" class="subbab">14.2 setState() dan Batasannya</h3>
  <p>
    Pada kelas yang mewarisi <code>StatefulWidget</code>, perubahan data lokal dikabarkan ke sistem menggunakan metode <code>setState(() { ... })</code>. Ketika fungsi ini dipanggil, Flutter menandai widget bersangkutan sebagai "kotor" (*dirty*) dan menjadwalkan eksekusi ulang metode <code>build()</code> pada frame animasi berikutnya. Batasan dari <code>setState()</code> adalah cakupannya yang bersifat lokal; metode ini ideal untuk interaksi satu halaman tunggal (seperti membuka dialog atau menghitung nilai form), namun tidak efisien jika digunakan untuk membagikan data antarlayar yang berjauhan.
  </p>

  <h3 id="sub14_3" class="subbab">14.3 Siklus Hidup State: initState hingga dispose</h3>
  <p>
    Objek <code>State</code> memiliki urutan siklus hidup (*lifecycle*) yang wajib dipahami oleh setiap mobile engineer:
  </p>
  <p class="num-item"><span class="n-badge">1.</span><span><strong>initState():</strong> Dijalankan tepat satu kali ketika widget pertama kali dimasukkan ke dalam pohon elemen. Tempat paling tepat untuk menginisialisasi controller dan mendaftarkan pendengar data (*listener*).</span></p>
  <p class="num-item"><span class="n-badge">2.</span><span><strong>build():</strong> Dipanggil pertama kali setelah <code>initState()</code>, dan akan dipanggil berulang kali setiap kali <code>setState()</code> dieksekusi untuk merender ulang antarmuka.</span></p>
  <p class="num-item"><span class="n-badge">3.</span><span><strong>dispose():</strong> Dijalankan saat widget dihapus secara permanen dari layar. Tempat krusial untuk menutup controller (seperti <code>TextEditingController</code> atau <code>AnimationController</code>) agar tidak memicu kebocoran memori (*memory leak*).</span></p>

  <h3 id="sub14_4" class="subbab">14.4 Latihan: To-Do List Lokal Sederhana</h3>
  <p class="no-indent">
    Mari kita bangun aplikasi pencatat tugas interaktif dengan penambahan item secara reaktif. Perhatikan pembagian kelas dan pemanggilan <code>setState()</code> bergaris pandu:
  </p>

  <pre class="code-block"><span class="com">// Halaman daftar tugas dengan state lokal penambahan item</span>
<span class="kwd">class</span> <span class="cls">HalamanDaftarTugas</span> <span class="kwd">extends</span> <span class="cls">StatefulWidget</span> {
<span class="guide">┆ </span><span class="kwd">const</span> <span class="cls">HalamanDaftarTugas</span>({<span class="kwd">super</span>.key});
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="ann">@override</span>
<span class="guide">┆ </span><span class="cls">State</span>&lt;<span class="cls">HalamanDaftarTugas</span>&gt; createState() =&gt; <span class="cls">_HalamanDaftarTugasState</span>();
}

<span class="kwd">class</span> <span class="cls">_HalamanDaftarTugasState</span> <span class="kwd">extends</span> <span class="cls">State</span>&lt;<span class="cls">HalamanDaftarTugas</span>&gt; {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">List</span>&lt;<span class="cls">String</span>&gt; _daftarTugas = [<span class="str">'Setup Flutter SDK'</span>, <span class="str">'Belajar Widget'</span>];
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="kwd">void</span> _tambahItemTugas(<span class="cls">String</span> judulBaru) {
<span class="guide">┆ </span><span class="guide">┆ </span>setState(() {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>_daftarTugas.add(judulBaru);
<span class="guide">┆ </span><span class="guide">┆ </span>});
<span class="guide">┆ </span>}
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="ann">@override</span>
<span class="guide">┆ </span><span class="cls">Widget</span> build(<span class="cls">BuildContext</span> context) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">Scaffold</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>appBar: <span class="cls">AppBar</span>(title: <span class="kwd">const</span> <span class="cls">Text</span>(<span class="str">'Daftar Tugas Harian'</span>)),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>body: <span class="cls">ListView</span>.builder(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>itemCount: _daftarTugas.length,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>itemBuilder: (context, index) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">ListTile</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>leading: <span class="kwd">const</span> <span class="cls">Icon</span>(<span class="cls">Icons</span>.check_circle_outline, color: <span class="cls">Colors</span>.blue),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>title: <span class="cls">Text</span>(_daftarTugas[index]),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>);
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>},
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>floatingActionButton: <span class="cls">FloatingActionButton</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>onPressed: () =&gt; _tambahItemTugas(<span class="str">'Tugas Baru #${_daftarTugas.length + 1}'</span>),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>child: <span class="kwd">const</span> <span class="cls">Icon</span>(<span class="cls">Icons</span>.add),
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>),
<span class="guide">┆ </span><span class="guide">┆ </span>);
<span class="guide">┆ </span>}
}</pre>

  <p>
    Fungsi <code>_tambahItemTugas</code> menambahkan judul baru ke dalam list <code>_daftarTugas</code> di dalam blok <code>setState()</code>. Begitu tombol melayang ditekan, Flutter mengeksekusi ulang <code>build()</code> sehingga <code>ListView.builder</code> langsung menampilkan baris baru di layar. Tanda panah <code>=&gt;</code> (*fat arrow*) adalah pintasan fungsi satu baris untuk mengembalikan nilai atau memanggil fungsi ringkas.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/preview_todo_app.png" alt="Preview Aplikasi To-Do List" style="max-height: 90pt;">
    <div class="book-caption">GAMBAR : Hasil tampilan antarmuka Aplikasi To-Do List Interaktif dengan status centang dan floating action button.</div>
  </div>


  <!-- ==============================================================
       BAB 15: STATE GLOBAL DAN POLA ARSITEKTUR
       ============================================================== -->
  <div id="bab15" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 15</div>
    </div>
    <div class="chapter-title-text">State Global dan Pola Arsitektur</div>
  </div>

  <p>
    Ketika aplikasi berkembang menjadi puluhan halaman (misalnya aplikasi e-commerce), data penting seperti keranjang belanja atau status login pengguna harus dapat diakses dari mana saja. Jika kita meneruskan data tersebut secara manual melewati belasan konstruktor widget anak yang sebenarnya tidak membutuhkannya, kita terjebak dalam masalah arsitektur yang dikenal sebagai <em>Prop Drilling</em>.
  </p>

  <h3 id="sub15_1" class="subbab">15.1 Mengatasi Masalah Prop Drilling</h3>
  <p>
    Solusi elegan mengatasi prop drilling adalah mengangkat status data (*lifting state up*) ke tingkat global di atas pohon widget menggunakan mekanisme penyedia data terpusat. Dengan cara ini, widget mana pun di kedalaman pohon dapat "berlangganan" langsung ke sumber data tanpa merepotkan widget perantara di atasnya.
  </p>

  <h3 id="sub15_2" class="subbab">15.2 Provider dan ChangeNotifier</h3>
  <p>
    Pustaka <strong>Provider</strong> yang direkomendasikan tim Google membungkus <code>InheritedWidget</code> menjadi kelas yang sangat mudah dipahami pemula. Model data cukup mewarisi <code>ChangeNotifier</code>, dan ketika data berubah, kita memanggil <code>notifyListeners()</code> untuk mengabari seluruh widget yang sedang mengamati model tersebut.
  </p>
  <p class="no-indent">
    Berikut adalah deklarasi model keranjang belanja global menggunakan ChangeNotifier:
  </p>
  <pre class="code-block"><span class="com">// Model data keranjang belanja yang dapat diakses dari halaman mana pun</span>
<span class="kwd">class</span> <span class="cls">ModelKeranjang</span> <span class="kwd">extends</span> <span class="cls">ChangeNotifier</span> {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">List</span>&lt;<span class="cls">String</span>&gt; _itemBelanja = [];
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Getter untuk membaca data secara read-only</span>
<span class="guide">┆ </span><span class="cls">List</span>&lt;<span class="cls">String</span>&gt; <span class="kwd">get</span> itemBelanja =&gt; <span class="cls">List</span>.unmodifiable(_itemBelanja);
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="kwd">void</span> tambahItem(<span class="cls">String</span> namaProduk) {
<span class="guide">┆ </span><span class="guide">┆ </span>_itemBelanja.add(namaProduk);
<span class="guide">┆ </span><span class="guide">┆ </span>notifyListeners(); <span class="com">// Memicu pembaruan otomatis pada semua widget pengamat</span>
<span class="guide">┆ </span>}
}</pre>
  <p>
    Fungsi <code>notifyListeners()</code> adalah sakelar utama: begitu sebuah produk dimasukkan via <code>tambahItem()</code>, ikon lencana angka di AppBar yang memanggil <code>context.watch&lt;ModelKeranjang&gt;()</code> akan seketika memperbarui jumlahnya tanpa me-render ulang seluruh layar.
  </p>

  <h3 id="sub15_3" class="subbab">15.3 Pengenalan Riverpod</h3>
  <p>
    <code>Riverpod</code> adalah evolusi modern dari pencipta Provider yang dirancang untuk mengatasi keterbatasan BuildContext. Riverpod sepenuhnya aman sejak waktu kompilasi (*compile-time safe*), mendukung dependensi asinkron (*FutureProvider*), dan membuat pengujian logika bisnis tanpa antarmuka (*headless unit testing*) menjadi jauh lebih sederhana.
  </p>

  <h3 id="sub15_4" class="subbab">15.4 Arsitektur BLoC & Cubit (Event & State)</h3>
  <p>
    Pola <strong>BLoC (Business Logic Component)</strong> memisahkan logika bisnis dari tampilan antarmuka secara mutlak menggunakan aliran data (*Stream*). Antarmuka hanya bertugas mengirimkan aksi bernama <strong>Event</strong> (misalnya: <code>TombolBeliDitekan</code>), BLoC memprosesnya, lalu memancarkan <strong>State</strong> baru (misalnya: <code>TransaksiBerhasil</code> atau <code>SaldoTidakCukup</code>). Pola ini adalah standar wajib di aplikasi perbankan dan fintech berskala besar.
  </p>

  <h3 id="sub15_5" class="subbab">15.5 Matriks Pemilihan Solusi State Management</h3>
  <table class="book-table">
    <tr>
      <th>Pendekatan</th>
      <th>Tingkat Kerumitan</th>
      <th>Skenario Penggunaan Terbaik</th>
    </tr>
    <tr>
      <td><strong>setState</strong></td>
      <td>Sangat Rendah</td>
      <td>Interaksi form lokal 1 halaman, sakelar tema, animasi tombol</td>
    </tr>
    <tr>
      <td><strong>Provider</strong></td>
      <td>Rendah - Menengah</td>
      <td>Aplikasi komersial skala kecil hingga menengah (standar industri)</td>
    </tr>
    <tr>
      <td><strong>BLoC / Riverpod</strong></td>
      <td>Menengah - Tinggi</td>
      <td>Aplikasi enterprise perbankan, e-commerce multinasional, tim besar</td>
    </tr>
  </table>


  <!-- ==============================================================
       BAB 16: FORMULIR DAN VALIDASI
       ============================================================== -->
  <div id="bab16" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 16</div>
    </div>
    <div class="chapter-title-text">Formulir dan Validasi</div>
  </div>

  <p>
    Formulir adalah pintu gerbang interaksi transaksi: registrasi akun nasabah, pembayaran kartu kredit, hingga pengiriman ulasan. Validasi yang ramah dan seketika (*real-time feedback*) mencegah data korup masuk ke database backend.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/assets/images/bab8_form_validation.jpg" onerror="this.src='file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/bab8_form_validation.jpg'" alt="Anatomi Formulir dan Validasi">
    <div class="book-caption">GAMBAR : Validasi formulir: GlobalKey sebagai pengawas, TextFormField sebagai penerima input, dan indikator pesan kesalahan real-time.</div>
  </div>

  <h3 id="sub16_1" class="subbab">16.1 Form dan GlobalKey&lt;FormState&gt;</h3>
  <p>
    Untuk mengelola sekumpulan kotak masukan secara serentak, kita membungkusnya di dalam widget <code>Form</code> dan mengaitkannya dengan sebuah kunci pengawas: <code>final _formKey = GlobalKey&lt;FormState&gt;();</code>. Melalui kunci ini, satu baris kode <code>_formKey.currentState!.validate()</code> sanggup memeriksa keabsahan seluruh kolom input sekaligus.
  </p>

  <h3 id="sub16_2" class="subbab">16.2 Logika Validator Real-Time</h3>
  <p class="no-indent">
    Setiap kolom masukan menggunakan <code>TextFormField</code> yang dilengkapi parameter fungsi validasi logika bergaris pandu:
  </p>
  <pre class="code-block"><span class="cls">TextFormField</span>(
<span class="guide">┆ </span>decoration: <span class="kwd">const</span> <span class="cls">InputDecoration</span>(
<span class="guide">┆ </span><span class="guide">┆ </span>labelText: <span class="str">'Alamat Email Perusahaan'</span>,
<span class="guide">┆ </span><span class="guide">┆ </span>prefixIcon: <span class="cls">Icon</span>(<span class="cls">Icons</span>.email_outlined),
<span class="guide">┆ </span><span class="guide">┆ </span>border: <span class="cls">OutlineInputBorder</span>(),
<span class="guide">┆ </span>),
<span class="guide">┆ </span>keyboardType: <span class="cls">TextInputType</span>.emailAddress,
<span class="guide">┆ </span>validator: (inputNilai) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">if</span> (inputNilai == <span class="kwd">null</span> || inputNilai.trim().isEmpty) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="str">'Email wajib diisi!'</span>;
<span class="guide">┆ </span><span class="guide">┆ </span>}
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">if</span> (!inputNilai.contains(<span class="str">'@'</span>) || !inputNilai.contains(<span class="str">'.'</span>)) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="str">'Format email tidak valid (contoh: user@mail.com)'</span>;
<span class="guide">┆ </span><span class="guide">┆ </span>}
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="kwd">null</span>; <span class="com">// Mengembalikan null menandakan input valid tanpa error</span>
<span class="guide">┆ </span>},
)</pre>
  <p>
    Fungsi <code>validator</code> menerima teks yang diketikkan pengguna. Jika teks tidak sesuai kriteria, fungsi mengembalikan teks peringatan yang otomatis dirender merah di bawah kotak input. Bila input valid, fungsi mengembalikan <code>null</code>.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/preview_form_validation.png" alt="Preview Validasi Formulir" style="max-height: 90pt;">
    <div class="book-caption">GAMBAR : Hasil tampilan antarmuka formulir saat mendeteksi kesalahan format email secara real-time.</div>
  </div>

  <h3 id="sub16_3" class="subbab">16.3 Keyboard Type dan FocusNode</h3>
  <p>
    Tingkatkan kenyamanan pengguna dengan menyajikan jenis keyboard yang relevan: gunakan <code>TextInputType.phone</code> untuk angka telepon dan <code>TextInputType.number</code> untuk jumlah uang. Manfaatkan <code>FocusNode</code> untuk memindahkan kursor fokus secara otomatis ke kolom password begitu pengguna menekan tombol Enter di kolom email.
  </p>


  <!-- ==============================================================
       BAB 17: OPERASI ASYNCHRONOUS DI UI
       ============================================================== -->
  <div id="bab17" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 17</div>
    </div>
    <div class="chapter-title-text">Operasi Asynchronous di UI</div>
  </div>

  <p>
    Menghubungkan operasi asinkron dengan tampilan antarmuka menuntut arsitektur yang mampu menangani tiga kondisi secara anggun: fase menunggu respons (loading), fase kegagalan koneksi (error), dan fase keberhasilan data (data success).
  </p>

  <h3 id="sub17_1" class="subbab">17.1 FutureBuilder (Loading, Error, Data)</h3>
  <p class="no-indent">
    Widget <code>FutureBuilder</code> menangani status asinkron secara otomatis:
  </p>
  <pre class="code-block"><span class="cls">FutureBuilder</span>&lt;<span class="cls">String</span>&gt;(
<span class="guide">┆ </span>future: ambilDataFromServer(),
<span class="guide">┆ </span>builder: (context, snapshot) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">if</span> (snapshot.connectionState == <span class="cls">ConnectionState</span>.waiting) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="kwd">const</span> <span class="cls">Center</span>(child: <span class="cls">CircularProgressIndicator</span>());
<span class="guide">┆ </span><span class="guide">┆ </span>}
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">if</span> (snapshot.hasError) <span class="kwd">return</span> <span class="cls">Center</span>(child: <span class="cls">Text</span>(<span class="str">'Error: ${snapshot.error}'</span>));
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">Center</span>(child: <span class="cls">Text</span>(<span class="str">'Data Diterima: ${snapshot.data}'</span>));
<span class="guide">┆ </span>},
)</pre>
  <p>
    Parameter <code>snapshot.connectionState</code> memeriksa status koneksi; saat bernilai <code>ConnectionState.waiting</code>, animasi pemutar disajikan. Jika terjadi kesalahan, blok <code>snapshot.hasError</code> menangkapnya secara aman.
  </p>

  <h3 id="sub17_2" class="subbab">17.2 StreamBuilder untuk Data Real-Time</h3>
  <p>
    Jika FutureBuilder hanya merender satu kali saat operasi selesai, maka <code>StreamBuilder</code> terus memperbarui antarmuka setiap kali ada data baru yang dipancarkan oleh Stream. Sangat ideal untuk aplikasi pesan instan (*chatting*), skor pertandingan olahraga langsung, atau pelacakan pergerakan kurir pada peta.
  </p>

  <h3 id="sub17_3" class="subbab">17.3 Safeguard mounted Sebelum setState</h3>
  <p>
    Kesalahan fatal yang sering dialami pengembang pemula adalah memanggil <code>setState()</code> setelah operasi jaringan selesai, padahal pengguna telah menekan tombol kembali dan meninggalkan halaman tersebut. Untuk mencegah crash, selalu sisipkan pemeriksaan pengaman: <code>if (!mounted) return;</code> tepat sebelum memanggil setState.
  </p>


  <!-- ==============================================================
       BAB 18: JARINGAN DAN REST API
       ============================================================== -->
  <div id="bab18" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 18</div>
    </div>
    <div class="chapter-title-text">Jaringan dan REST API</div>
  </div>

  <p>
    Sebagian besar aplikasi komersial berkomunikasi dengan backend melalui arsitektur REST API (*Representational State Transfer*) menggunakan format pertukaran data JSON (*JavaScript Object Notation*).
  </p>

  <h3 id="sub18_1" class="subbab">18.1 Konsep HTTP Client: Method & Header</h3>
  <p>
    Empat kata kerja HTTP utama dalam komunikasi klien-server: <strong>GET</strong> (mengambil data dari server), <strong>POST</strong> (mengirim data baru untuk disimpan), <strong>PUT/PATCH</strong> (memperbarui data yang sudah ada), dan <strong>DELETE</strong> (menghapus data). Setiap permintaan dapat menyertakan *Headers* untuk mengotentikasi token akses Bearer JWT.
  </p>

  <h3 id="sub18_2" class="subbab">18.2 Paket http dan dio</h3>
  <p>
    Paket <code>http</code> dari tim pengembang Dart sangat ringan dan cocok untuk integrasi API mendasar. Namun untuk aplikasi kelas enterprise, paket <code>dio</code> sangat disukai karena memiliki fitur canggih bawaan seperti *interceptor* (penyisipan token otomatis pada setiap request), pembatalan permintaan (*cancel token*), dan pemantauan persentase pengunggahan berkas besar.
  </p>

  <h3 id="sub18_3" class="subbab">18.3 Serialisasi JSON: fromJson & toJson</h3>
  <p class="no-indent">
    Jangan pernah mengakses data respons menggunakan string dinamis mentah seperti <code>response['nama']</code> karena rentan salah ketik (*typo*). Selalu konversikan JSON ke dalam kelas model bertipe kuat (*strongly typed*):
  </p>
  <pre class="code-block"><span class="com">// Model data mahasiswa dengan pabrik serialisasi JSON bolak-balik</span>
<span class="kwd">class</span> <span class="cls">Mahasiswa</span> {
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">int</span> id;
<span class="guide">┆ </span><span class="kwd">final</span> <span class="cls">String</span> namaLengkap;
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="cls">Mahasiswa</span>({<span class="kwd">required</span> <span class="kwd">this</span>.id, <span class="kwd">required</span> <span class="kwd">this</span>.namaLengkap});
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Konstruktor factory untuk mengubah Map JSON dari API menjadi objek Dart</span>
<span class="guide">┆ </span><span class="kwd">factory</span> <span class="cls">Mahasiswa</span>.fromJson(<span class="cls">Map</span>&lt;<span class="cls">String</span>, <span class="kwd">dynamic</span>&gt; json) {
<span class="guide">┆ </span><span class="guide">┆ </span><span class="kwd">return</span> <span class="cls">Mahasiswa</span>(
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>id: json[<span class="str">'id'</span>] <span class="kwd">as</span> <span class="cls">int</span>,
<span class="guide">┆ </span><span class="guide">┆ </span><span class="guide">┆ </span>namaLengkap: json[<span class="str">'nama'</span>] <span class="kwd">as</span> <span class="cls">String</span>,
<span class="guide">┆ </span><span class="guide">┆ </span>);
<span class="guide">┆ </span>}
<span class="guide">┆ </span>
<span class="guide">┆ </span><span class="com">// Metode untuk mengubah objek Dart menjadi Map JSON saat mengirim data ke server</span>
<span class="guide">┆ </span><span class="cls">Map</span>&lt;<span class="cls">String</span>, <span class="kwd">dynamic</span>&gt; toJson() =&gt; {<span class="str">'id'</span>: id, <span class="str">'nama'</span>: namaLengkap};
}</pre>
  <p>
    Konstruktor <code>factory Mahasiswa.fromJson</code> membaca data mentah dari server dan memetakannya ke atribut kelas yang aman. Sebaliknya, <code>toJson()</code> menyiapkan payload bodi saat Anda melakukan HTTP POST.
  </p>

  <h3 id="sub18_4" class="subbab">18.4 Menangani Timeout & Error Jaringan</h3>
  <p>
    Koneksi internet di lapangan sering kali tidak stabil. Selalu atur batas waktu maksimal via properti <code>timeout(const Duration(seconds: 12))</code> dan tangkap kegagalan menggunakan blok <code>try-catch (SocketException)</code> agar aplikasi dapat menampilkan pesan ramah: "Koneksi terputus, periksa kuota data Anda."
  </p>


  <!-- ==============================================================
       BAB 19: PENYIMPANAN LOKAL
       ============================================================== -->
  <div id="bab19" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 19</div>
    </div>
    <div class="chapter-title-text">Penyimpanan Lokal</div>
  </div>

  <p>
    Aplikasi mobile yang handal harus tetap fungsional meskipun pengguna sedang berada di dalam terowongan kereta atau daerah tanpa jangkauan sinyal (*offline-first capability*). Data lokal disimpan langsung ke memori flash internal perangkat.
  </p>

  <h3 id="sub19_1" class="subbab">19.1 shared_preferences untuk Key-Value</h3>
  <p>
    Paket <code>shared_preferences</code> menyimpan pasangan kunci-nilai sederhana (seperti boolean, integer, string). Sangat ideal untuk menyimpan preferensi tema (gelap/terang), ID bahasa yang dipilih pengguna, atau token autentikasi sesi login.
  </p>

  <h3 id="sub19_2" class="subbab">19.2 sqflite untuk Database Relasional SQLite</h3>
  <p>
    Jika aplikasi Anda membutuhkan penyimpanan terstruktur dengan relasi tabel, kunci asing (*foreign keys*), transaksi finansial, dan kueri SQL yang rumit (seperti filter produk berdasarkan rentang harga), maka <code>sqflite</code> adalah standar industri yang teruji.
  </p>

  <h3 id="sub19_3" class="subbab">19.3 Hive dan NoSQL Berkecepatan Tinggi</h3>
  <p>
    <code>Hive</code> adalah basis data NoSQL berorientasi dokumen yang ditulis murni menggunakan Dart. Kecepatan baca dan tulisnya jauh melampaui SQLite tradisional karena data disimpan langsung dalam bentuk biner tanpa lapisan jembatan native C++. Sangat cocok untuk *caching* ribuan artikel berita atau item keranjang belanja offline.
  </p>

  <h3 id="sub19_4" class="subbab">19.4 Akses Path Berkas dengan path_provider</h3>
  <p>
    Sistem operasi Android dan iOS mengisolasi penyimpanan setiap aplikasi di dalam lingkungan pasir (*sandbox*). Pustaka resmi <code>path_provider</code> menyediakan fungsi <code>getApplicationDocumentsDirectory()</code> untuk menemukan direktori penyimpanan dokumen aman yang dijamin tidak akan dihapus sembarangan oleh sistem operasi saat ruang memori ponsel mulai menipis.
  </p>


  <!-- ==============================================================
       BAB 20: PACKAGES DAN PUB.DEV
       ============================================================== -->
  <div id="bab20" class="chapter-header">
    <div class="chapter-badge-container">
      <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/chapter_box.png" class="chapter-badge-img">
      <div class="chapter-badge-text">BAB 20</div>
    </div>
    <div class="chapter-title-text">Packages dan Pub.dev</div>
  </div>

  <p>
    Kekuatan terbesar ekosistem Flutter terletak pada komunitas pengembang global yang berkontribusi di repositori resmi paket pustaka: <strong>pub.dev</strong>.
  </p>

  <div class="book-figure">
    <img src="file:///home/dev-alvin/PROJECTS/MOBILE/buku flutter/assets/images/pubdev_screenshot.png" alt="Tangkapan Layar Situs Resmi pub.dev">
    <div class="book-caption">GAMBAR : Repositori resmi pub.dev: Menampilkan skor Pub Points, metrik popularitas, serta panduan instalasi paket.</div>
  </div>

  <h3 id="sub20_1" class="subbab">20.1 Kriteria Pemilihan Paket di pub.dev</h3>
  <p>
    Sebelum memutuskan untuk menambahkan pustaka pihak ketiga ke dalam proyek komersial, selalu periksa tiga indikator kualitas utama pada halaman paket:
  </p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Pub Points:</strong> Skor penilaian kualitas kode otomatis (maksimal 140 poin) yang menguji dukungan null safety, kelengkapan dokumentasi, dan pemeliharaan dependensi.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Popularity Score & Likes:</strong> Persentase unduhan dan jumlah tanda suka dari komunitas developer dunia.</span></p>
  <p class="num-item"><span class="n-badge">•</span><span><strong>Flutter Favorite:</strong> Lencana penghargaan resmi dari komite ekosistem Google untuk pustaka yang terbukti sangat stabil dan bermutu tinggi.</span></p>

  <h3 id="sub20_2" class="subbab">20.2 Menambah Dependensi & pubspec.lock</h3>
  <p>
    Cara termodern untuk memasang paket adalah mengetikkan perintah baris perintah langsung di terminal: <code>flutter pub add nama_paket</code>. Flutter akan secara otomatis mencari versi stabil terbaru yang cocok dan mendaftarkannya ke berkas <code>pubspec.yaml</code>. Di samping itu, berkas <code>pubspec.lock</code> menyimpan jejak hash versi spesifik dari setiap pustaka turunan untuk memastikan kode proyek dapat dikompilasi secara identik oleh seluruh anggota tim kerja.
  </p>

  <h3 id="sub20_3" class="subbab">20.3 Mengatasi Konflik Versi Dependensi</h3>
  <p>
    Jika dua pustaka eksternal membutuhkan versi library pendukung yang saling bertentangan (*version mismatch*), jalankan perintah analisis <code>flutter pub outdated</code> untuk melihat pohon dependensi, atau lakukan pembaruan serentak dengan <code>flutter pub upgrade --major-versions</code>.
  </p>

  <div class="section-summary-title">Ringkasan Bab 14-20:</div>
  <p>
    Manajemen state lokal dan global mengendalikan reaktivitas visual antarmuka secara presisi, divalidasi oleh formulir yang tangguh, dihubungkan ke server cloud menggunakan REST API dan model data JSON yang aman, serta diabadikan di penyimpanan lokal offline SQLite dan Hive demi keandalan sistem kelas dunia.
  </p>
"""
