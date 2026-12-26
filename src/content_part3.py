"""Chapters 12-16, Closing, Appendices, Large-Letter A-Z Glossary & Index for BUKU AJAR FLUTTER PERMATA."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
    glossary_az,
    illus_fig,
    latihan_bab,
    orig_fig,
    ringkasan_bab,
    sec,
    ss_fig,
    table_box,
    term_box,
)


def build_bab_12_to_end() -> str:
    parts = []

    # ==================== BAB 12 ====================
    parts.append(chapter_open(
        12,
        "Aplikasi Interaktif: StatefulWidget &amp; setState()",
        [
            "Aplikasi sungguhan bukanlah poster kaku yang tidak bereaksi saat ditekan. Ketika pengguna mengetuk tombol tambah angka, mencentang daftar tugas, atau menyalakan sakelar tema, layar harus langsung berubah memperbarui diri—mekanisme hidup inilah yang digerakkan oleh konsep bernama <b>State</b>."
        ]
    ))

    parts.append(sec("sec-12-1", "12.1 Memahami State: Rumus Emas UI Berubah Saat Data Berubah"))
    parts.append(def_alinea([
        "Bayangkan perbedaan papan pengumuman kertas statis dengan papan skor elektronik di stadion olahraga: kapan pun angka skor di memori berubah, papan lampu langsung memperbarui nyala angkanya seketika. Di Flutter, segala data dinamis yang dapat berubah sewaktu aplikasi berjalan disebut <i>State</i>, dengan rumus kerja sederhana: tampilan layar adalah hasil lukisan langsung dari data aktif saat ini.",
        "Oleh sebab itu, setiap bagian layar yang butuh berubah setelah ditekan tidak lagi menggunakan <code>StatelessWidget</code> yang kaku, melainkan naik kelas menjadi <code>StatefulWidget</code> agar punya ingatan memori data terpisah bernama objek <code>State</code>."
    ]))
    parts.append(illus_fig("bab7_stateful_lifecycle.jpg", "Gambar: Perbedaan patung statis (StatelessWidget) dengan robot pengendali angka dinamis (StatefulWidget) via setState().", max_h="62mm"))

    parts.append(sec("sec-12-2", "12.2 Cara Kerja setState() &amp; Siklus Hidup initState hingga dispose"))
    parts.append(def_alinea([
        "Jika kamu mengubah isi variabel daftar tugas di dalam kode biasa tanpa melapor kepada Flutter, layar HP akan diam saja karena tidak tahu datanya baru berganti! Agar Flutter langsung memanggil ulang fungsi <code>build()</code> untuk melukis tampilan terbaru, bungkus baris kode pengubah variabelmu di dalam perintah pemanggil <code>setState(() { ... })</code>.",
        "Selain <code>setState()</code>, objek <code>State</code> memiliki tiga momen siklus hidup utama yang perlu dikenali pemula: <code>initState()</code> berjalan satu kali tepat saat halaman baru dibuka (cocok untuk menyiapkan data awal), <code>build()</code> berjalan ulang setiap ada perubahan layar, dan <code>dispose()</code> berjalan saat halaman ditutup permanen guna mematikan controller supaya RAM tidak bocor."
    ]))

    parts.append(sec("sec-12-3", "12.3 Aplikasi Praktik: Daftar Tugas Harian Interaktif (To-Do)"))
    parts.append(def_alinea([
        "Mari kita gabungkan kemampuan <code>StatefulWidget</code>, <code>ListView.builder</code>, dan <code>FloatingActionButton</code> ke dalam aplikasi pencatat tugas interaktif lengkap: tiap kali tombol tambah (+) di pojok bawah diklik, baris tugas baru langsung masuk ke daftar dan muncul di layar.",
    ]))
    parts.append(code_box(
        "Dart: Aplikasi daftar tugas harian interaktif berbasis StatefulWidget",
        'class HalamanDaftarTugas extends StatefulWidget {\n  const HalamanDaftarTugas({super.key});\n\n  @override\n  State<HalamanDaftarTugas> createState() => _HalamanDaftarTugasState();\n}\n\nclass _HalamanDaftarTugasState extends State<HalamanDaftarTugas> {\n  final List<String> _tugas = [\n    \'Setup Flutter SDK\',\n    \'Belajar Widget Dasar\',\n    \'Praktik Row & Column\',\n  ];\n\n  void _tambahTugasBaru() {\n    setState(() {\n      _tugas.add(\'Tugas Belajar #${_tugas.length + 1}\');\n    });\n  }\n\n  @override\n  Widget build(BuildContext context) {\n    return Scaffold(\n      appBar: AppBar(title: const Text(\'Daftar Tugas Harian\')),\n      body: ListView.builder(\n        itemCount: _tugas.length,\n        itemBuilder: (context, index) {\n          return ListTile(\n            leading: const Icon(Icons.check_circle_outline, color: Colors.blue),\n            title: Text(_tugas[index]),\n          );\n        },\n      ),\n      floatingActionButton: FloatingActionButton(\n        onPressed: _tambahTugasBaru,\n        child: const Icon(Icons.add),\n      ),\n    );\n  }\n}',
        allow_break=True
    ))
    parts.append(ss_fig("ss_12_todo_app.png", "Screenshot: Tampilan nyata HalamanDaftarTugas dirender oleh Flutter 3.50.1."))
    parts.append(table_box(
        ["Istilah State &amp; Interaksi", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Dua Class StatefulWidget</b>", "Pasangan class publik pembungkus luar plus class privat pengelola memori data di dalamnya (awalan <code>_</code> menandai sifat privat file).", "<code>class HalamanDaftarTugas extends StatefulWidget</code> berpasangan dengan <code>class _HalamanDaftarTugasState extends State&lt;HalamanDaftarTugas&gt;</code>."],
            ["<b><code>createState()</code></b>", "Jembatan penghubung agar Widget publik memanggil class State penyimpan datanya.", "<code>State&lt;HalamanDaftarTugas&gt; createState() =&gt; _HalamanDaftarTugasState();</code>."],
            ["<b>Variabel State (<code>_tugas</code>)</b>", "Daftar data hidup yang nilainya boleh berubah sewaktu pengguna menekan tombol.", "<code>final List&lt;String&gt; _tugas = ['Setup Flutter SDK', ...];</code>."],
            ["<b><code>setState(() { ... })</code></b>", "Bel laporan wajib agar Flutter langsung memanggil ulang <code>build()</code> melukis layar terbaru sesudah data diubah.", "<code>setState(() { _tugas.add(...); });</code> di dalam fungsi <code>_tambahTugasBaru</code>."],
            ["<b><code>initState()</code> &amp; <code>dispose()</code></b>", "<code>initState</code> jalan sekali saat halaman baru dibuka; <code>dispose</code> jalan saat halaman ditutup guna membersihkan memori.", "Dipakai di dalam class <code>_...State</code> bila memasang pengamat seperti <code>TextEditingController</code>."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(ringkasan_bab(12, [
        "Gunakan <code>StatefulWidget</code> ketika layar atau komponen harus memperbarui tampilan setelah menerima ketukan atau data baru.",
        "Perubahan variabel UI wajib dibungkus <code>setState(() { ... })</code> agar Flutter melukis ulang <code>build()</code>.",
        "Siapkan data/controller di <code>initState()</code> dan bersihkan selalu controller di <code>dispose()</code> saat halaman ditutup."
    ]))
    parts.append(latihan_bab(12, [
        "Apa yang akan terlihat di layar HP apabila kita menulis <code>_tugas.add('Item Baru');</code> di tombol tanpa membungkusnya dengan <code>setState(() { ... })</code>?",
        "Sebutkan urutan eksekusi antara metode <code>initState()</code>, <code>build()</code>, dan <code>dispose()</code>!"
    ], "Tambahkan ikon tombol tempat sampah (<code>Icons.delete</code>) pada properti <code>trailing</code> setiap <code>ListTile</code> di atas sehingga pengguna bisa menghapus tugas tertentu melalui <code>setState(() => _tugas.removeAt(index))</code>."))
    parts.append(chapter_close())

    # ==================== BAB 13 ====================
    parts.append(chapter_open(
        13,
        "Formulir Masukan Pengguna (TextField, Form, &amp; Validasi)",
        [
            "Bagaimana aplikasi pendaftaran, catatan, atau login menerima ketikan teks nama serta kata sandi dari jari pengguna lalu mengecek apakah format emailnya valid sebelum dikirim? Di bab ini kita membedah penangkapan input via <code>TextField</code> dan tameng validasi <code>Form</code>."
        ]
    ))

    parts.append(sec("sec-13-1", "13.1 Membaca Ketikan Pengguna via TextField &amp; TextEditingController"))
    parts.append(def_alinea([
        "Berbeda dengan HTML yang membaca input memakai atribut <code>name</code> saat tombol kirim ditekan, di Flutter kita memasang seorang pengamat khusus bernama <code>TextEditingController</code> ke dalam kotak ketik <code>TextField</code> supaya nilai tulisan di dalamnya bisa dibaca lewat <code>controller.text</code> kapan saja—dan jangan lupa membersihkan controller tersebut di dalam <code>dispose()</code> bila halaman selesai dipakai.",
    ]))
    parts.append(code_box(
        "Dart: Menangkap ketikan kotak TextField menggunakan TextEditingController",
        '// 1. Pasang pengamat di dalam class State:\nfinal _namaController = TextEditingController();\n\n@override\nvoid dispose() {\n  _namaController.dispose(); // Wajib bersih-bersih agar RAM tidak bocor\n  super.dispose();\n}\n\n// 2. Hubungkan controller ke TextField dan baca hasilnya lewat .text:\nTextField(\n  controller: _namaController,\n  decoration: const InputDecoration(labelText: \'Nama Panggilan\', border: OutlineInputBorder()),\n)\n// Cara membaca ketikannya saat tombol disimpan:\n// String isiNama = _namaController.text;'
    ))

    parts.append(sec("sec-13-2", "13.2 Mengamankan Isian Memakai TextFormField, Form, &amp; Validasi"))
    parts.append(def_alinea([
        "Jika halaman memiliki banyak kotak isian sekaligus, mengecek kolom kosong satu per satu terasa merepotkan. Membungkus deretan kotak <code>TextFormField</code> ke dalam satu induk <code>Form</code> berbekal kunci kendali <code>GlobalKey&lt;FormState&gt;</code> mengizinkan kamu memicu validasi seluruh kolom sekaligus cukup lewat satu perintah <code>_formKey.currentState!.validate()</code>—seketika muncul pesan merah rapi di bawah kolom yang melanggar aturan.",
    ]))
    parts.append(illus_fig("bab8_form_validation.jpg", "Gambar: Analogi loket pemeriksa dokumen Form Validation yang memunculkan centang hijau atau peringatan kesalahan seketika.", max_h="58mm"))
    parts.append(code_box(
        "Dart: Formulir pendaftaran tervalidasi otomatis dengan Form &amp; GlobalKey",
        'final _formKey = GlobalKey<FormState>();\n\nForm(\n  key: _formKey,\n  child: Padding(\n    padding: const EdgeInsets.all(16),\n    child: Column(\n      crossAxisAlignment: CrossAxisAlignment.stretch,\n      children: [\n        TextFormField(\n          initialValue: \'Rina Putri\',\n          decoration: const InputDecoration(\n            labelText: \'Nama Lengkap\',\n            border: OutlineInputBorder(),\n            prefixIcon: Icon(Icons.person),\n          ),\n        ),\n        const SizedBox(height: 12),\n        TextFormField(\n          initialValue: \'rina.gmail.com\',\n          decoration: const InputDecoration(\n            labelText: \'Alamat Email\',\n            border: OutlineInputBorder(),\n            prefixIcon: Icon(Icons.email),\n          ),\n          validator: (v) => (v == null || !v.contains(\'@\'))\n              ? \'Email wajib memakai tanda @\'\n              : null,\n        ),\n        const SizedBox(height: 16),\n        ElevatedButton(\n          onPressed: () {\n            if (_formKey.currentState!.validate()) {\n              // Semua kolom valid (mengembalikan null), lanjut simpan data!\n            }\n          },\n          child: const Text(\'Daftar Sekarang\'),\n        ),\n      ],\n    ),\n  ),\n)',
        "Perhatikan aturan fungsi <code>validator</code>: kembalikan teks kalimat error bila salah, dan kembalikan <code>null</code> apabila isian pengguna sudah benar!",
        allow_break=True
    ))
    parts.append(ss_fig("ss_13_form_validasi.png", "Screenshot: Validasi Form Flutter menampilkan bingkai merah dan pesan kesalahan persis di bawah Email tidak sah."))
    parts.append(table_box(
        ["Istilah Formulir Flutter", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b><code>GlobalKey&lt;FormState&gt;</code></b>", "Kunci pengontrol jarak jauh untuk menguji validasi semua kolom <code>Form</code> serentak.", "<code>final _formKey = GlobalKey&lt;FormState&gt;();</code> lalu dipasang pada <code>Form(key: _formKey, ...)</code>."],
            ["<b><code>InputDecoration</code></b>", "Pembentuk bingkai kotak input, tulisan petunjuk <code>labelText</code>, serta ikon depan.", "<code>decoration: const InputDecoration(labelText: 'Alamat Email', border: OutlineInputBorder(), ...)</code>."],
            ["<b><code>validator</code></b>", "Fungsi pemeriksa tiap ketikan: mengembalikan teks error jika salah, atau <code>null</code> bila sudah benar.", "<code>validator: (v) =&gt; (v == null || !v.contains('@')) ? 'Email wajib...' : null</code>."],
            ["<b><code>_formKey.currentState!.validate()</code></b>", "Menjalankan seluruh pemeriksaan input sekaligus dan mengembalikan <code>true</code> apabila bebas error.", "Baris <code>if (_formKey.currentState!.validate()) { ... }</code> di dalam tombol."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(sec("sec-13-3", "13.3 Menggunakan Checkbox, Switch, &amp; DropdownButton"))
    parts.append(def_alinea([
        "Tidak semua input cocok diketik bebas dengan keyboard karena rawan salah ketik; untuk persetujuan syarat gunakan kotak centang <code>Checkbox</code>, untuk sakelar nyala/mati seperti WiFi pakai <code>Switch</code>, dan untuk memilih satu opsi dari daftar tetap (semisal pilihan jurusan) pakai menu turun <code>DropdownButton&lt;String&gt;</code> yang diperbarui lewat <code>setState()</code>.",
    ]))
    parts.append(code_box(
        "Dart: Pola dasar Switch &amp; Checkbox memperbarui nilai lewat onChanged",
        'bool _setuju = false;\n\nSwitchListTile(\n  title: const Text(\'Aktifkan Notifikasi Belajar\'),\n  value: _setuju,\n  onChanged: (nilaiBaru) {\n    setState(() => _setuju = nilaiBaru);\n  },\n)'
    ))

    parts.append(ringkasan_bab(13, [
        "Gunakan <code>TextEditingController</code> (wajib dibersihkan di <code>dispose()</code>) untuk membaca atau mengubah isi teks secara langsung.",
        "Pasangkan <code>Form</code>, <code>GlobalKey&lt;FormState&gt;</code>, dan <code>TextFormField.validator</code> guna memvalidasi banyak kolom serentak.",
        "Manfaatkan <code>Checkbox</code>, <code>Switch</code>, dan <code>DropdownButton</code> bagi pilihan boolean atau opsi pasti."
    ]))
    parts.append(latihan_bab(13, [
        "Mengapa fungsi <code>validator</code> mengembalikan nilai <code>null</code> bukan <code>true</code> saat ketikan formulir dinyatakan sah?",
        "Di metode mana pada <code>StatefulWidget</code> kita harus memanggil <code>_namaController.dispose()</code>?"
    ], "Tambahkan kolom ketiga bertipe kata sandi (tambahkan properti <code>obscureText: true</code>) ke formulir di atas dengan validasi minimal 6 huruf!"))
    parts.append(chapter_close())

    # ==================== BAB 14 ====================
    parts.append(chapter_open(
        14,
        "Mengambil Data Internet (REST API) &amp; Simpan Lokal",
        [
            "Aplikasi nyata jarang hidup sendirian tanpa data luar—aplikasi cuaca mengambil prakiraan terkini dari server internet, sementara pengaturan aplikasi tetap tersimpan walau ponsel dimatikan. Di bab ini kita belajar mengunduh paket resmi, mengambil data JSON internet, hingga menyimpan preferensi ke memori HP."
        ]
    ))

    parts.append(sec("sec-14-1", "14.1 Menambah Pustaka Tambahan dari pub.dev (http &amp; shared_preferences)"))
    parts.append(def_alinea([
        "Sama seperti tukang bangunan tidak membuat paku dan semen sendiri dari nol melainkan membelinya di toko bahan bangunan, developer Flutter mengunduh fitur siap pakai teruji (<i>packages</i>) dari katalog resmi komunitas dunia bernama <code>pub.dev</code>—cukup ketik satu baris perintah terminal <code>flutter pub add</code> tanpa perlu mengetik manual berkas <code>pubspec.yaml</code>.",
    ]))
    parts.append(orig_fig("pubdev_screenshot.png", "Gambar: Portal resmi pub.dev tempat ribuan paket Flutter & Dart bersertifikat siap dipasang via terminal.", max_h="58mm"))
    parts.append(term_box(
        "Terminal: Memasang paket koneksi HTTP &amp; penyimpanan lokal seketika",
        "flutter pub add http\nflutter pub add shared_preferences"
    ))

    parts.append(sec("sec-14-2", "14.2 Mengambil Data JSON Internet Menggunakan async &amp; FutureBuilder"))
    parts.append(def_alinea([
        "Mengunduh data dari server di internet butuh waktu sepersekian detik hingga beberapa detik tergantung sinyal HP pengguna. Agar layar ponsel tidak membeku macet saat menunggu, Dart memakai mekanisme janji tugas tertunda bernama <code>Future</code> bersama penunggu asinkron <code>async/await</code> dan format bingkisan data universal berbentuk pasangan kata kunci bernama <i>JSON</i>—sementara widget pintar <code>FutureBuilder</code> langsung mengurus tiga kondisi layar sekaligus: memutar indikator loading saat menunggu, menampilkan pesan ramah saat sinyal putus, lalu menggambar data begitu paket JSON tiba.",
    ]))
    parts.append(illus_fig("ai_api_kurir_json.png", "Gambar: Analogi REST API & JSON sebagai pelayan kurir pembawa paket kotak data dari dapur Server menuju aplikasi Flutter.", max_h="60mm"))
    parts.append(code_box(
        "Dart: Mengambil daftar data JSON dari REST API dan menampilkannya lewat FutureBuilder",
        'import \'dart:convert\';\nimport \'package:http/http.dart\' as http;\n\nFuture<Map<String, dynamic>> ambilDataArtikel() async {\n  final respon = await http.get(\n    Uri.parse(\'https://jsonplaceholder.typicode.com/posts/1\'),\n  );\n  if (respon.statusCode == 200) {\n    // Ubah teks mentah JSON menjadi kamus Map yang mudah dibaca Dart\n    return jsonDecode(respon.body) as Map<String, dynamic>;\n  }\n  throw Exception(\'Gagal memuat data (kode ${respon.statusCode})\');\n}\n\n// Di dalam metode build() layar kamu:\nFutureBuilder<Map<String, dynamic>>(\n  future: ambilDataArtikel(),\n  builder: (context, snapshot) {\n    if (snapshot.connectionState == ConnectionState.waiting) {\n      return const Center(child: CircularProgressIndicator()); // Loading berputar\n    }\n    if (snapshot.hasError) {\n      return Center(child: Text(\'Gangguan koneksi: ${snapshot.error}\'));\n    }\n    final data = snapshot.data!;\n    return ListTile(\n      title: Text(data[\'title\']),\n      subtitle: Text(data[\'body\']),\n    );\n  },\n)',
        "Pastikan di file <code>android/app/src/main/AndroidManifest.xml</code> tercantum izin internet: <code>&lt;uses-permission android:name=\"android.permission.INTERNET\"/&gt;</code> saat rilis Android.",
        allow_break=True
    ))
    parts.append(table_box(
        ["Istilah API &amp; Asinkron", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b><code>Future&lt;...&gt;</code> &amp; <code>async</code>/<code>await</code></b>", "<i>Future</i> adalah janji paket data yang belum datang seketika; <code>await</code> menungguinya tiba tanpa memacetkan layar.", "<code>Future&lt;Map&lt;String, dynamic&gt;&gt; ambilDataArtikel() async { final respon = await http.get(...); }</code>."],
            ["<b><code>http.get</code> &amp; <code>statusCode == 200</code></b>", "Mengirim panggilan ambil data ke alamat URL; angka <code>200</code> adalah kode standar internet berarti sukses.", "<code>await http.get(Uri.parse('https://...'))</code> lalu <code>if (respon.statusCode == 200)</code>."],
            ["<b><code>jsonDecode(...)</code></b>", "Penerjemah teks mentah format JSON dari server menjadi kamus <code>Map</code> agar mudah diambil dengan kunci <code>data['title']</code>.", "<code>return jsonDecode(respon.body) as Map&lt;String, dynamic&gt;;</code> (berasal dari <code>import 'dart:convert';</code>)."],
            ["<b><code>FutureBuilder</code> &amp; <code>snapshot</code></b>", "Widget pengawas status kiriman data (sedang memuat / gagal / tiba) yang terangkum di variabel <code>snapshot</code>.", "<code>snapshot.connectionState == ConnectionState.waiting</code> (loading), <code>snapshot.hasError</code> (error), <code>snapshot.data!</code> (siap pakai)."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(sec("sec-14-3", "14.3 Menyimpan Pengaturan Lokal Permanen via SharedPreferences"))
    parts.append(def_alinea([
        "Variabel biasa di dalam RAM akan langsung lenyap kosong setiap kali pengguna menutup aplikasi dari daftar <i>Recent Apps</i>. Untuk menyimpan setelan sederhana permanen seperti status login, nama pengguna, atau pilihan tema gelap di memori internal HP secara aman, kita memakai paket ringan <code>shared_preferences</code> berkonsep kunci-dan-nilai.",
    ]))
    parts.append(code_box(
        "Dart: Menyimpan dan membaca kembali nama pengguna dari memori permanen HP",
        'import \'package:shared_preferences/shared_preferences.dart\';\n\nFuture<void> simpanNamaPengguna(String nama) async {\n  final prefs = await SharedPreferences.getInstance();\n  await prefs.setString(\'nama_aktif\', nama);\n}\n\nFuture<String> bacaNamaPengguna() async {\n  final prefs = await SharedPreferences.getInstance();\n  return prefs.getString(\'nama_aktif\') ?? \'Tamu Permata\';\n}'
    ))

    parts.append(ringkasan_bab(14, [
        "Tambahkan pustaka resmi dari <code>pub.dev</code> secara bersih melalui perintah <code>flutter pub add nama_paket</code>.",
        "Gunakan paket <code>http</code>, <code>jsonDecode</code>, serta widget <code>FutureBuilder</code> untuk menangani proses loading, error sinyal, dan tampilkan data API.",
        "Simpan preferensi sederhana agar tidak hilang saat aplikasi ditutup memakai <code>SharedPreferences</code>."
    ]))
    parts.append(latihan_bab(14, [
        "Jelaskan tugas fungsi <code>jsonDecode(respon.body)</code> setelah paket data diterima dari internet!",
        "Tiga status apa saja yang wajib ditangani di dalam blok <code>builder</code> milik widget <code>FutureBuilder</code>?"
    ], "Coba pasang paket <code>http</code> pada proyek percobaanmu lalu panggil URL contoh <code>https://jsonplaceholder.typicode.com/users</code> dan tampilkan nama-namanya ke dalam <code>ListView.builder</code>!"))
    parts.append(chapter_close())

    # ==================== BAB 15 ====================
    parts.append(chapter_open(
        15,
        "Animasi Halus, Layar Responsif, &amp; Detektif Error (Debugging)",
        [
            "Aplikasi berkelas bukan cuma berfungsi benar, melainkan juga terasa hidup lewat animasi halus, tampil proporsional baik di HP mini maupun tablet lebar, dan bebas error tersembunyi. Di bab ini kita melengkapi jurus pemoles akhir serta belajar menjadi detektif error yang tenang."
        ]
    ))

    parts.append(sec("sec-15-1", "15.1 Animasi Otomatis Tanpa Rumus Rumit Memakai AnimatedContainer &amp; Hero"))
    parts.append(def_alinea([
        "Dahulu membuat gerakan mulus dari kotak kecil ke kotak besar menuntut perhitungan matematis kerangka waktu yang panjang; di Flutter kamu cukup mengganti <code>Container</code> biasa menjadi <code>AnimatedContainer</code> berbekal durasi milidetik, maka sistem otomatis menggambar animasi pergeseran warna maupun lebar secara halus setiap kali <code>setState()</code> dipicu. Untuk menerbangkan gambar dari halaman daftar ke halaman detail seolah melayang menyatu, bungkus kedua gambar berpasangan memakai widget <code>Hero</code> dengan <code>tag</code> yang sama persis.",
    ]))
    parts.append(illus_fig("bab10_micro_animations.jpg", "Gambar: Efek animasi transisi Hero yang menerbangkan kartu mulus antarlayar tanpa rumus fisika manual.", max_h="58mm"))
    parts.append(code_box(
        "Dart: Kotak tombol yang berubah ukuran dan warna mulus dengan AnimatedContainer",
        'AnimatedContainer(\n  duration: const Duration(milliseconds: 350),\n  curve: Curves.easeInOut,\n  width: _melebar ? 220 : 120,\n  height: 50,\n  decoration: BoxDecoration(\n    color: _melebar ? const Color(0xFF02569B) : Colors.blueGrey,\n    borderRadius: BorderRadius.circular(_melebar ? 25 : 8),\n  ),\n  child: const Center(\n    child: Text(\'Sentuh Saya\', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),\n  ),\n)'
    ))
    parts.append(table_box(
        ["Istilah Animasi", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b><code>AnimatedContainer</code> &amp; <code>duration</code></b>", "Kotak yang meluncur halus berubah ukuran, warna, maupun lengkungan sudut sepanjang durasi yang ditetapkan.", "<code>AnimatedContainer( duration: const Duration(milliseconds: 350), curve: Curves.easeInOut, ... )</code>."],
            ["<b>Operator Ternary (<code>? :</code>)</b>", "Cara singkat menulis syarat <i>if/else</i> dalam satu baris untuk menentukan dua nilai berbeda.", "<code>width: _melebar ? 220 : 120</code> (jika <code>_melebar</code> true pakai <code>220</code>, selain itu <code>120</code>)."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(sec("sec-15-2", "15.2 Desain Luwes di Layar HP &amp; Tablet via MediaQuery &amp; LayoutBuilder"))
    parts.append(def_alinea([
        "Aplikasi yang terlihat gagah di layar ponsel ramping bisa tampak kosong merentang aneh saat dibuka di tablet atau mode mendatar (<i>landscape</i>). Untuk menyesuaikan jumlah kolom secara adaptif ibarat air mengisi wadah gelas berbeda bentuk, kamu bisa mengintip lebar layar saat ini lewat <code>MediaQuery.sizeOf(context).width</code> atau membaca sisa lebar ruang kotak induk memakai <code>LayoutBuilder</code> (misalnya menampilkan 1 kolom bila lebar &lt; 600 piksel dan 2 kolom bila layar lebih lebar).",
    ]))
    parts.append(illus_fig("bab9_responsive_layout.jpg", "Gambar: Analogi air mengalir Desain Responsif—satu basis kode otomatis menyesuaikan tata letak dari ponsel ke tablet lebar.", max_h="58mm"))
    parts.append(code_box(
        "Dart: Menyesuaikan tampilan HP vs Tablet menggunakan MediaQuery &amp; LayoutBuilder",
        '// 1. Membaca total lebar layar HP lewat MediaQuery:\nfinal lebarLayar = MediaQuery.sizeOf(context).width;\n\n// 2. Mengubah jumlah kolom otomatis menurut ukuran ruang kotak induk:\nLayoutBuilder(\n  builder: (context, ukuran) {\n    final adalahTablet = ukuran.maxWidth >= 600;\n    return adalahTablet ? const TampilanDuaKolom() : const TampilanSatuKolom();\n  },\n)'
    ))

    parts.append(sec("sec-15-3", "15.3 Memburu Bug UI dengan Widget Inspector &amp; Tabel Error Pemula"))
    parts.append(def_alinea([
        "Ketika tampilan mendadak memunculkan kotak merah atau elemen berdempetan miring tanpa sebab jelas, jangan buru-buru menghapus seluruh kode! Saat <code>flutter run</code> aktif di terminal, tekan huruf <code>p</code> kecil untuk menyalakan fitur <i>Debug Paint</i>—garis tepi batas kotak setiap Widget langsung tergambar di layar HP, atau klik tab <i>Flutter Inspector</i> di VS Code guna menyorot pohon tata letak secara langsung.",
    ]))
    parts.append(table_box(
        ["Pesan / Gejala Error Pemula", "Penyebab Paling Sering", "Solusi Cepat Memperbaikinya"],
        [
            ["<b>Garis belang kuning-hitam (RenderFlex overflowed)</b>", "Anak di <code>Row</code> atau tinggi <code>Column</code> melebihi ukuran layar HP.", "Bungkus teks panjang dengan <code>Expanded</code>, atau bungkus <code>Column</code> dengan <code>SingleChildScrollView</code>."],
            ["<b>BoxDecoration + color argument exception</b>", "Menaruh properti <code>color</code> di luar padahal <code>decoration</code> sudah dipasang.", "Pindahkan <code>color: ...</code> ke dalam <code>BoxDecoration(...)</code>."],
            ["<b>Vertical viewport given unbounded height</b>", "Menaruh <code>ListView</code> di dalam <code>Column</code> langsung tanpa batas tinggi.", "Bungkus <code>ListView</code> memakai <code>Expanded</code> atau beri <code>shrinkWrap: true</code>."],
            ["<b>Null check operator used on a null value</b>", "Memaksa memakai tanda <code>!</code> pada variabel yang ternyata masih kosong.", "Pakai operator aman <code>??</code> atau periksa <code>if (data != null)</code> sebelum diakses."],
            ["<b>Unable to load asset</b>", "Indentasi <code>pubspec.yaml</code> tidak tepat 2 spasi atau lupa <code>flutter pub get</code>.", "Rapikan spasi YAML lalu tekan <b>Hot Restart (R)</b> penuh."],
        ],
        ["30%", "34%", "36%"]
    ))

    parts.append(ringkasan_bab(15, [
        "<code>AnimatedContainer</code> dan <code>Hero</code> memberi animasi halus bermodalkan durasi serta kurva tanpa perhitungan manual.",
        "Gunakan <code>MediaQuery</code> dan <code>LayoutBuilder</code> agar UI tetap nyaman dari layar ponsel hingga tablet lebar.",
        "Manfaatkan tombol <code>p</code> (<i>Debug Paint</i>) di terminal dan panduan tabel error untuk memburu bug layout dalam hitungan menit."
    ]))
    parts.append(latihan_bab(15, [
        "Bagaimana cara menampilkan <i>Debug Paint</i> di layar HP saat aplikasi sedang dijalankan via terminal VS Code?",
        "Mengapa menaruh <code>ListView</code> langsung di dalam <code>Column</code> memicu error <i>unbounded height</i> dan bagaimana memperbaikinya?"
    ], "Uji kotak <code>AnimatedContainer</code> di atas di layar HP, lalu aktifkan sejenak tombol <code>p</code> di terminal untuk melihat garis batas padding setiap widget secara visual!"))
    parts.append(chapter_close())

    # ==================== BAB 16 ====================
    parts.append(chapter_open(
        16,
        "Proyek Akhir: Aplikasi Catatan Belajar (CatatKu) &amp; Rilis .apk",
        [
            "Selamat datang di garis finis perjalanan belajarmu dari nol mutlak! Kini saatnya menggabungkan seluruh kemampuan Widget, Layout, <code>ListView</code>, <code>StatefulWidget</code>, <code>Form</code>, serta Navigasi ke dalam proyek akhir nyata aplikasi catatan belajar bernama <b>CatatKu</b> sekaligus membungkusnya menjadi file <code>.apk</code> siap pasang."
        ]
    ))

    parts.append(sec("sec-16-1", "16.1 Merancang Wireframe, Alur Layar, &amp; Struktur Folder Proyek"))
    parts.append(def_alinea([
        "Sebelum langsung mengetik seratus baris kode ke satu file tunggal, kebiasaan sehat seorang rekayasawan perangkat lunak adalah memisahkan file sesuai tugasnya seperti memisahkan dapur, ruang tamu, dan kamar tidur di denah rumah—misalnya file khusus kerangka data di <code>models/</code> serta layar utama dan layar tambah catatan di dalam <code>screens/</code>.",
    ]))
    parts.append(orig_fig("clean_architecture_diagram.png", "Gambar: Gambaran konsep pemisahan tanggung jawab kode rapi ala standar industri (UI, Logika, dan Data terpisah).", max_h="52mm"))
    parts.append(term_box(
        "Terminal &amp; Struktur Folder Rapi Proyek Akhir catat_ku/",
        "flutter create catat_ku\ncd catat_ku\n\ncatat_ku/\n├── lib/\n│   ├── main.dart                  <-- Pintu masuk & MaterialApp tema biru\n│   ├── models/catatan.dart        <-- Cetak biru class Catatan\n│   └── screens/\n│       ├── beranda_screen.dart    <-- Layar daftar catatan + tombol + Tambah\n│       └── tambah_screen.dart     <-- Layar form tervalidasi tambah catatan\n└── pubspec.yaml"
    ))

    parts.append(sec("sec-16-2", "16.2 Membuat Model Data &amp; Halaman Utama CatatKuApp"))
    parts.append(def_alinea([
        "Mari mulai membangun cetakan data <code>Catatan</code> berisi judul materi beserta keterangannya di <code>models/catatan.dart</code>, kemudian kita rakit layar utamanya lengkap kotak ringkasan jumlah catatan di atas, daftar kartu materi memakai <code>ListView.builder</code>, dan tombol melayang <code>FloatingActionButton.extended</code> di pojok bawah.",
    ]))
    parts.append(code_box(
        "Dart: File lib/models/catatan.dart dan bagian utama beranda_screen.dart",
        '// 1. File: lib/models/catatan.dart\nclass Catatan {\n  final String judul;\n  final String materiBab;\n  const Catatan({required this.judul, required this.materiBab});\n}\n\n// 2. Potongan build() di lib/screens/beranda_screen.dart\nScaffold(\n  appBar: AppBar(\n    backgroundColor: const Color(0xFF02569B),\n    foregroundColor: Colors.white,\n    title: const Text(\'CatatKu — Belajar Flutter\'),\n  ),\n  body: Padding(\n    padding: const EdgeInsets.all(14),\n    child: Column(\n      crossAxisAlignment: CrossAxisAlignment.start,\n      children: [\n        Container(\n          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),\n          decoration: BoxDecoration(\n            color: const Color(0xFFE0F2FE),\n            borderRadius: BorderRadius.circular(10),\n          ),\n          child: Row(\n            children: [\n              const Icon(Icons.menu_book, color: Color(0xFF02569B)),\n              const SizedBox(width: 8),\n              Text(\n                \'${_daftarCatatan.length} Catatan Belajar Tersimpan\',\n                style: const TextStyle(fontWeight: FontWeight.bold),\n              ),\n            ],\n          ),\n        ),\n        const SizedBox(height: 10),\n        Expanded(\n          child: ListView.builder(\n            itemCount: _daftarCatatan.length,\n            itemBuilder: (_, i) => Card(\n              margin: const EdgeInsets.only(bottom: 8),\n              child: ListTile(\n                leading: const Icon(Icons.note_alt, color: Color(0xFF02569B)),\n                title: Text(_daftarCatatan[i].judul, style: const TextStyle(fontWeight: FontWeight.w600)),\n                subtitle: Text(_daftarCatatan[i].materiBab),\n              ),\n            ),\n          ),\n        ),\n      ],\n    ),\n  ),\n  floatingActionButton: FloatingActionButton.extended(\n    onPressed: _bukaLayarTambah,\n    icon: const Icon(Icons.add),\n    label: const Text(\'Tambah\'),\n  ),\n)',
        allow_break=True
    ))
    parts.append(table_box(
        ["Istilah Proyek Akhir", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Model Class (<code>Catatan</code>)</b>", "Cetakan struktur tiap objek catatan berisi tepat 2 kolom (judul &amp; bab) agar rapi dan bebas salah ketik nama kunci.", "<code>class Catatan { final String judul; final String materiBab; ... }</code>."],
            ["<b><code>Expanded(child: ListView.builder(...))</code></b>", "Memberi batas tinggi pasti kepada daftar gulir agar tidak memicu error <i>unbounded height</i> di dalam <code>Column</code>.", "<code>Expanded( child: ListView.builder(...) )</code>."],
            ["<b><code>FloatingActionButton.extended</code></b>", "Tombol aksi melayang versi lebar yang mampu menampung ikon sekaligus tulisan label berdampingan.", "<code>FloatingActionButton.extended(onPressed: _bukaLayarTambah, icon: ..., label: const Text('Tambah'))</code>."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(sec("sec-16-3", "16.3 Menambah Layar Form Catatan &amp; Pengujian Lengkap"))
    parts.append(def_alinea([
        "Begitu pengguna menekan tombol <code>+ Tambah</code> di beranda, kita mendorong layar kedua <code>TambahScreen</code> lewat <code>await Navigator.push(...)</code>; setelah pengguna mengisi form ber-<code>GlobalKey</code> valid dan menekan simpan, layar kedua memanggil <code>Navigator.pop(context, catatanBaru)</code> untuk menitipkan objek baru pulang ke beranda lalu langsung muncul di layar via <code>setState()</code>.",
    ]))
    parts.append(code_box(
        "Dart: Menangani kembalian data catatan baru di _bukaLayarTambah()",
        'Future<void> _bukaLayarTambah() async {\n  final hasil = await Navigator.push<Catatan>(\n    context,\n    MaterialPageRoute(builder: (_) => const TambahScreen()),\n  );\n  if (hasil != null) {\n    setState(() {\n      _daftarCatatan.add(hasil);\n    });\n  }\n}'
    ))
    parts.append(ss_fig("ss_16_proyek_akhir.png", "Screenshot: Tampilan akhir aplikasi CatatKu yang dirender langsung dari kode Flutter 3.50.1 di atas."))

    parts.append(sec("sec-16-4", "16.4 Mengompilasi File Installer .apk untuk Ponsel Android Asli"))
    parts.append(def_alinea([
        "Sampai tahap ini kamu sudah menjalankan karya nyata selama tahap uji coba, dan sekarang waktunya menyulap proyekmu menjadi file installer aplikasi Android mandiri berekstensi <code>.apk</code> yang dapat dikirim lewat WhatsApp atau dipasang di ponsel teman tanpa laptop.",
    ]))
    parts.append(term_box(
        "Terminal: Membangun APK ringan siap distribusi per arsitektur prosesor",
        "# Memecah file APK khusus arsitektur HP (arm64 modern jadi ~15-18 MB ringan!)\nflutter build apk --split-per-abi",
        "Setelah build sukses, ambil file <code>build/app/outputs/flutter-apk/app-arm64-v8a-release.apk</code> untuk langsung dipasang di mayoritas smartphone Android modern! Bila kelak ingin mengunggah ke Google Play Store, jalankan <code>flutter build appbundle</code>."
    ))

    parts.append(ringkasan_bab(16, [
        "Pisahkan kode model data (<code>models/</code>) dan layar halaman (<code>screens/</code>) agar proyek berkembang mudah dirawat.",
        "Kombinasi <code>StatefulWidget</code> + <code>ListView.builder</code> + <code>Form</code> + <code>Navigator.push/pop</code> sudah sanggup melahirkan aplikasi catatan utuh yang bermanfaat.",
        "Perintah <code>flutter build apk --split-per-abi</code> menghasilkan berkas <code>.apk</code> berukuran hemat untuk langsung dibagikan ke ponsel Android."
    ]))
    parts.append(latihan_bab(16, [
        "Mengapa memakai perintah <code>flutter build apk --split-per-abi</code> membuat ukuran berkas <code>.apk</code> menjadi jauh lebih ramping?",
        "Di folder mana hasil berkas <code>app-arm64-v8a-release.apk</code> disimpan setelah perintah build selesai?"
    ], "Lengkapi proyek <b>CatatKu</b> milikmu dengan tombol hapus catatan (<code>Dismissible</code> atau ikon hapus) dan penyimpanan permanen <code>SharedPreferences</code> supaya catatanmu tidak hilang walau aplikasi ditutup penuh, lalu build menjadi file <code>.apk</code> pertamamu!"))
    parts.append(chapter_close())

    # ==================== KATA PENUTUP PENULIS ====================
    parts.append("""
<div class="page-break" id="penutup">
  <h1 class="section-heading-center">KATA PENUTUP PENULIS</h1>
  <h2>Langkah Selanjutnya Menuju Mobile Developer Andal</h2>
  <p>Selamat telah menuntaskan seluruh 16 bab perjalanan dari nol mutlak—bahkan bila kamu membuka halaman pertama dengan belum pernah menyentuh sebaris pun kode pemrograman—hingga kini mampu membangun dan mengemas aplikasi Android nyatamu sendiri dalam format <code>.apk</code>.</p>
  <p>Ingatlah bahwa keahlian rekayasa aplikasi ponsel bertumbuh bukan dari menghafal ribuan nama properti widget di luar kepala, melainkan dari keberanian mengetik kode sendiri, menenangkan diri saat melihat pesan error merah di terminal, serta rutin melatih logika pemecahan masalah langkah demi langkah.</p>
  <p>Dari pondasi kuat ini, langkah berikutnya yang sangat menarik menantimu: mengeksplorasi penyimpanan database lokal terstruktur <i>SQLite/Hive</i>, otentikasi pengguna modern, manajemen state skala besar (<i>Provider / Riverpod / BLoC</i>), hingga memublikasikan karya orisinal pertamamu ke Google Play Store.</p>
  <p><b>Teruslah berkarya, dan wujudkan ide-ide digital terbaikmu bersama keluarga besar PERMATA!</b></p>
</div>
""")

    # ==================== LAMPIRAN ====================
    parts.append("""
<div class="page-break" id="lampiran-a">
  <h1 class="section-heading-center">LAMPIRAN</h1>
  <h2>Lampiran A: Referensi Cepat Widget Inti Flutter</h2>
""")
    parts.append(table_box(
        ["Kelompok", "Widget Kunci", "Kegunaan Singkat (Bab)"],
        [
            ["<b>Kerangka Utama</b>", "<code>MaterialApp</code>, <code>Scaffold</code>, <code>AppBar</code>, <code>FloatingActionButton</code>, <code>SafeArea</code>", "Atap aplikasi tema Material 3 dan rangka satu layar standar (Bab 5, 6)."],
            ["<b>Tata Letak</b>", "<code>Container</code>, <code>Padding</code>, <code>SizedBox</code>, <code>Center</code>, <code>Row</code>, <code>Column</code>, <code>Expanded</code>, <code>Stack</code>, <code>Positioned</code>", "Mengatur kotak, ruang jarak, jajaran sejajar, sisa ruang, dan tumpukan lapisan (Bab 7)."],
            ["<b>Konten &amp; Aksi</b>", "<code>Text</code>, <code>Icon</code>, <code>Image.asset</code>, <code>CircleAvatar</code>, <code>ElevatedButton</code>, <code>OutlinedButton</code>, <code>TextButton</code>", "Teks bergaya, ikon vektor, foto lokal, serta tiga tingkat penekanan tombol (Bab 8)."],
            ["<b>Daftar &amp; Kartu</b>", "<code>ListView.builder</code>, <code>ListView.separated</code>, <code>GridView.builder</code>, <code>Card</code>, <code>ListTile</code>, <code>Divider</code>", "Menampilkan puluhan hingga ribuan baris/kotak hemat RAM (Bab 9)."],
            ["<b>State &amp; Form</b>", "<code>StatefulWidget</code>, <code>setState()</code>, <code>Form</code>, <code>TextFormField</code>, <code>TextEditingController</code>, <code>Switch</code>, <code>Checkbox</code>", "Mengubah UI saat data berubah dan memvalidasi masukan pengguna (Bab 12, 13)."],
            ["<b>Navigasi &amp; Data</b>", "<code>Navigator.push/pop</code>, <code>FutureBuilder</code>, <code>AnimatedContainer</code>, <code>MediaQuery</code>, <code>LayoutBuilder</code>", "Pindah layar, muat JSON internet, animasi mudah, dan tampilan responsif (Bab 11, 14, 15)."],
        ],
        ["20%", "42%", "38%"]
    ))

    parts.append('<h2 id="lampiran-b">Lampiran B: Pemecahan Masalah &amp; Error Umum Pemula</h2>')
    parts.append(table_box(
        ["Gejala / Error di Layar atau Terminal", "Penyebab Umum", "Langkah Cepat Perbaikan"],
        [
            ["<b>Garis kuning-hitam (RenderFlex overflowed)</b>", "Isi <code>Row</code>/<code>Column</code> melebihi ukuran layar.", "Bungkus anak <code>Row</code> dengan <code>Expanded</code> atau <code>Column</code> dengan <code>SingleChildScrollView</code>."],
            ["<b>flutter command not found</b>", "Folder <code>flutter/bin</code> belum masuk Environment Variable PATH.", "Tambahkan ke <i>PATH</i> Windows atau <code>~/.bashrc</code> Linux lalu buka ulang terminal (Bab 3)."],
            ["<b>Unable to load asset</b>", "Indentasi <code>pubspec.yaml</code> salah spasi atau salah tulis nama folder/file.", "Pastikan tepat 2 spasi sebelum <code>assets:</code> dan 4 spasi sebelum <code>- assets/...</code> lalu <b>Hot Restart (R)</b>."],
            ["<b>Android license status unknown</b>", "Persetujuan lisensi Android SDK belum dikonfirmasi.", "Jalankan <code>flutter doctor --android-licenses</code> lalu tekan <code>y</code> berulang kali."],
            ["<b>Layar tidak berubah saat variabel ditambah</b>", "Mengubah variabel di luar fungsi <code>setState()</code>.", "Bungkus kode pengubah nilai di dalam <code>setState(() { ... });</code> (Bab 12)."],
        ],
        ["28%", "32%", "40%"]
    ))

    parts.append('<h2 id="lampiran-c">Lampiran C: Cheat Sheet Terminal &amp; Shortcut VS Code</h2>')
    parts.append(table_box(
        ["Perintah / Pintasan", "Fungsi Utama", "Kapan Dipakai"],
        [
            ["<code>flutter doctor -v</code>", "Cek lengkap kesiapan SDK, Android, &amp; editor", "Setelah instalasi atau saat error lingkungan"],
            ["<code>flutter create nama_apk</code>", "Membuat folder proyek aplikasi Flutter baru", "Memulai proyek aplikasi baru"],
            ["<code>flutter pub add nama_paket</code>", "Memasang paket pustaka resmi dari <code>pub.dev</code>", "Butuh fitur HTTP, penyimpanan lokal, ikon, dll."],
            ["<code>r</code> / <code>R</code> / <code>p</code> (saat <code>flutter run</code>)", "Hot Reload / Hot Restart / Debug Paint UI", "Saat memoles antarmuka di layar HP/emulator"],
            ["<code>stless</code> / <code>stful</code> + Enter", "Snippet kilat kerangka Widget di VS Code", "Setiap membuat komponen Widget baru"],
            ["<code>Ctrl + .</code> (Quick Fix VS Code)", "Bungkus widget dengan Padding, Center, Column, Expanded", "Setiap saat menata ulang pohon Widget"],
        ],
        ["28%", "40%", "32%"]
    ))
    parts.append("</div>\n")

    # ==================== GLOSARIUM HURUF BESAR A-Z & INDEKS ====================
    parts.append("""
<div class="page-break" id="glosarium">
  <h1 class="section-heading-center">GLOSARIUM A–Z &amp; INDEKS</h1>
  <p>Daftar istilah inti pemrograman Dart dan Flutter bagi pemula, dikelompokkan berdasarkan abjad huruf awal:</p>
""")
    glossary = [
        ("APK (Android Package)", "Berkas installer aplikasi Android siap pasang hasil kompilasi perintah <code>flutter build apk</code>."),
        ("AppBar", "Bilah judul di bagian paling atas halaman <code>Scaffold</code> yang biasa memuat nama halaman dan tombol kembali."),
        ("Async & Await", "Kata kunci Dart agar fungsi menunggu proses berwaktu (seperti mengambil data internet) tanpa membekukan layar HP."),
        ("BuildContext", "Alamat referensi lokasi suatu Widget di dalam pohon hirarki agar dapat mengakses tema atau navigator."),
        ("Class & Object", "Cetakan rancangan program (<i>class</i>) dan benda nyata hasil cetakannya (<i>object</i>); seluruh Widget berbentuk class."),
        ("Column & Row", "Widget pengatur tata letak satu dimensi; <code>Row</code> menjajar ke samping (horizontal), <code>Column</code> menyusun ke bawah (vertikal)."),
        ("Container", "Kotak pembungkus serbaguna untuk mengatur warna latar, sudut lengkung, border, padding dalam, dan margin luar."),
        ("Compile", "Proses menerjemahkan kode ketikan manusia menjadi bahasa mesin cepat siap jalan di HP."),
        ("Dart", "Bahasa pemrograman resmi buatan Google yang dipakai untuk menulis seluruh logika dan tampilan Flutter."),
        ("Dispose", "Siklus akhir sebelum halaman ditutup untuk membersihkan controller agar memori tidak bocor."),
        ("Emulator", "Perangkat Android tiruan berbasis perangkat lunak di layar komputer untuk menguji aplikasi."),
        ("Expanded", "Pembungkus anak di dalam <code>Row</code> atau <code>Column</code> agar menyita sisa ruang tersedia secara adil dan mencegah overflow."),
        ("FutureBuilder", "Widget pintar yang memantau proses asinkron <code>Future</code> dan otomatis mengganti tampilan antara loading, error, dan data siap."),
        ("Hot Reload & Hot Restart", "<code>Hot Reload (r)</code> menyegarkan kode UI kurang dari 1 detik sambil mempertahankan data aktif; <code>Hot Restart (R)</code> mereset dari awal."),
        ("JSON (JavaScript Object Notation)", "Format teks ringkas berpasangan kunci-nilai untuk bertukar data antara aplikasi HP dengan server internet."),
        ("List & Map", "<code>List</code> menyimpan deretan data berurutan indeks mulai 0, sedangkan <code>Map</code> menyimpan data berpasangan kata kunci dan isi."),
        ("ListView.builder", "Daftar gulir efisien yang hanya merender item yang tampak di layar demi menghemat RAM."),
        ("Material 3 & ThemeData", "Sistem bahasa desain resmi Google untuk menyeragamkan warna, bentuk tombol, serta mode terang/gelap seluruh aplikasi."),
        ("Navigator (Push & Pop)", "Mekanisme tumpukan layar; <code>push()</code> menumpuk layar tujuan baru, <code>pop()</code> menutupnya kembali ke layar sebelumnya."),
        ("Null Safety (? & ??)", "Perlindungan bahasa Dart yang melarang variabel bernilai kosong tak disengaja guna mencegah crash mendadak."),
        ("Pub.dev & Pubspec.yaml", "<code>pub.dev</code> adalah gudang paket tambahan komunitas; <code>pubspec.yaml</code> adalah berkas pencatat paket & aset gambar proyek."),
        ("RenderFlex Overflow", "Peringatan garis belang kuning-hitam ketika isi Widget lebih lebar atau lebih tinggi daripada ruang layar tersedia."),
        ("Scaffold", "Kerangka standar satu layar lengkap berisi ruang untuk <code>appBar</code>, <code>body</code>, dan <code>floatingActionButton</code>."),
        ("SharedPreferences", "Paket penyimpan data ringan berkonsep kunci-nilai secara permanen di memori internal HP."),
        ("Stack & Positioned", "<code>Stack</code> menumpuk beberapa Widget bertumpuk secara 3D, sementara <code>Positioned</code> menaruh elemen pada koordinat pojok tepat."),
        ("StatefulWidget & setState()", "Widget dinamis yang tampilannya bisa berubah saat berjalan setiap kali <code>setState()</code> dipanggil memperbarui data."),
        ("StatelessWidget", "Widget statis ringan yang tampilannya tetap tidak berubah sendiri selama dipakai."),
        ("Variable (Variabel)", "Kotak simpanan berlabel di memori untuk menampung teks, angka, atau status benar/salah."),
        ("Widget", "Komponen balok pembentuk segala elemen tampilan, jarak, dan posisi di dalam aplikasi Flutter."),
    ]
    parts.append(glossary_az(glossary))

    parts.append('<h2>Indeks Topik Cepat</h2>')
    parts.append("""<div class="index-topics">
      <b>A–C:</b> AnimatedContainer &amp; Hero (Bab 15.1) &bull; APK Split-ABI (Bab 16.4) &bull; Async/Await &amp; API JSON (Bab 2.5, 14.2) &bull; BuildContext &amp; const (Bab 6.4) &bull; Card &amp; ListTile (Bab 9.2) &bull; Class &amp; Objek (Bab 2.5) &bull; ColorScheme M3 (Bab 10.1) &bull; Container &amp; SizedBox (Bab 7.1).<br>
      <b>D–G:</b> Dart dari Nol (Bab 2) &bull; Dark Mode Otomatis (Bab 10.2) &bull; Debug Paint &amp; Overflow (Bab 7.5, 15.3) &bull; Dispose &amp; InitState (Bab 12.2) &bull; ElevatedButton / OutlinedButton (Bab 8.3) &bull; Emulator &amp; HP Fisik (Bab 4.3–4.4) &bull; Expanded &amp; Spacer (Bab 7.3) &bull; Flutter Doctor (Bab 3.4) &bull; Form &amp; Validator (Bab 13.2) &bull; FutureBuilder (Bab 14.2) &bull; GridView.builder (Bab 9.3).<br>
      <b>H–P:</b> Hot Reload vs Restart (Bab 5.3) &bull; Image.asset &amp; pubspec.yaml (Bab 5.2, 8.2) &bull; Instalasi Windows/Linux &amp; PATH (Bab 3.2–3.3) &bull; List &amp; Map (Bab 2.4) &bull; ListView.builder (Bab 9.1) &bull; MediaQuery Responsif (Bab 15.2) &bull; Navigator Push/Pop (Bab 11.1–11.2) &bull; Null Safety ? / ?? (Bab 2.5) &bull; Percabangan if/else &amp; Loop for (Bab 2.3) &bull; Proyek Akhir CatatKu (Bab 16) &bull; Pub.dev (Bab 14.1).<br>
      <b>R–W:</b> Row &amp; Column (Bab 7.2) &bull; Scaffold &amp; MaterialApp (Bab 6.2) &bull; SharedPreferences (Bab 14.3) &bull; Stack &amp; Positioned (Bab 7.4) &bull; StatefulWidget &amp; setState (Bab 12) &bull; StatelessWidget (Bab 6.3) &bull; TextEditingController &amp; TextField (Bab 13.1) &bull; Variabel &amp; Tipe Data (Bab 2.2) &bull; VS Code UI Guides (Bab 4.2) &bull; Widget Tree (Bab 6.1).
    </div>""")
    parts.append("</div>\n")

    return "\n".join(parts)
