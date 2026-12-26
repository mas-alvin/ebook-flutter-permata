"""Chapters 6-11 for BUKU AJAR FLUTTER PERMATA."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
    illus_fig,
    latihan_bab,
    ringkasan_bab,
    sec,
    ss_fig,
    table_box,
)


def build_bab_6_to_11() -> str:
    parts = []

    # ==================== BAB 6 ====================
    parts.append(chapter_open(
        6,
        "Memahami Widget: Balok Lego Penyusun Layar Flutter",
        [
            "Kini saatnya membongkar rahasia paling penting di Flutter. Jika HTML memiliki tag seperti <code>&lt;p&gt;</code> dan <code>&lt;button&gt;</code>, maka di dalam Flutter seluruh benda yang kamu lihat—bahkan pengatur jarak dan perataan tengah—dibentuk dari satu konsep tunggal bernama <b>Widget</b>."
        ]
    ))

    parts.append(sec("sec-6-1", "6.1 Filosofi &quot;Semua Adalah Widget&quot; &amp; Membaca Pohon Widget"))
    parts.append(def_alinea([
        "Bayangkan kamu merakit kastel mainan dari ribuan keping balok Lego: satu balok teks diletakkan di dalam balok kotak warna, lalu disusun berbaris di dalam balok halaman utama. Filosofi inti Flutter bekerja persis sama—bukan cuma tombol atau tulisan, hal tak kasatmata seperti bantalan ruang (<code>Padding</code>) dan penengah layar (<code>Center</code>) pun berwujud Widget yang bertumpuk membentuk silsilah Pohon Widget (<i>Widget Tree</i>).",
    ]))
    parts.append(illus_fig("ai_widget_tree_keluarga.png", "Gambar: Analogi Pohon Widget yang menunjukkan hubungan induk-anak dari Scaffold hingga teks dan tombol di layar HP.", max_h="64mm"))
    parts.append(code_box(
        "Dart: Contoh nyata Pohon Widget (Parent &rarr; Child) seperti gambar di atas",
        'Scaffold(                     // Induk teratas 1 layar HP\n  appBar: AppBar(title: const Text(\'Judul\')), // Anak bagian kepala\n  body: Column(               // Induk penyusun ke bawah\n    children: [\n      const Text(\'Halo Dunia\'),              // Anak ke-1 di Column\n      ElevatedButton(onPressed: () {}, child: const Text(\'Mulai\')), // Anak ke-2\n    ],\n  ),\n)'
    ))
    parts.append(table_box(
        ["Istilah Konsep Widget", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Widget</b>", "Setiap elemen tampak di layar maupun pengatur tata letak tak kasatmata.", "<code>Scaffold(...)</code>, <code>AppBar(...)</code>, <code>Column(...)</code>, <code>Text(...)</code>, dan <code>ElevatedButton(...)</code>."],
            ["<b>Widget Tree (Pohon Widget)</b>", "Susunan sarang bertingkat di mana satu Widget induk membungkus Widget anak.", "<code>Scaffold</code> membungkus <code>Column</code>, lalu <code>Column</code> membungkus <code>Text</code> dan <code>ElevatedButton</code>."],
            ["<b>Parent &amp; Child</b>", "<i>Parent</i> adalah pembungkus luar; <i>Child</i> adalah isi di dalam properti <code>child:</code> atau <code>children:</code>.", "Pada <code>ElevatedButton(..., child: Text('Mulai'))</code>, <code>ElevatedButton</code> ialah Parent sedangkan <code>Text</code> adalah Child-nya."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(sec("sec-6-2", "6.2 Rangka Utama Satu Layar: MaterialApp &amp; Scaffold"))
    parts.append(def_alinea([
        "Sebelum menempelkan tombol atau foto ke dalam sebuah halaman HP, setiap aplikasi Flutter membutuhkan dua kerangka utama pembuka. Pembungkus terluar <code>MaterialApp</code> berperan layaknya atap bangunan yang memegang tema warna dan daftar rute aplikasi, sedangkan <code>Scaffold</code> bertindak sebagai denah kamar satu layar yang langsung menyiapkan tempat bagi kepala atas (<code>AppBar</code>), area isi tengah (<code>body</code>), hingga tombol melayang di pojok kanan bawah (<code>FloatingActionButton</code>).",
    ]))
    parts.append(illus_fig("bab2_scaffold_blueprint.jpg", "Gambar: Cetak biru struktur halaman Scaffold yang menyediakan slot AppBar, Body, dan FloatingActionButton.", max_h="62mm"))
    parts.append(code_box(
        "Dart: Rangka layar Scaffold dengan AppBar, Body, dan FloatingActionButton",
        'Scaffold(\n  appBar: AppBar(\n    backgroundColor: const Color(0xFF02569B),\n    foregroundColor: Colors.white,\n    title: const Text(\'Rangka Layar Scaffold\'),\n  ),\n  body: const Center(\n    child: Text(\n      \'Ini Area Body Utama\',\n      style: TextStyle(fontSize: 18, fontWeight: FontWeight.w500),\n    ),\n  ),\n  floatingActionButton: FloatingActionButton(\n    onPressed: () {},\n    backgroundColor: const Color(0xFF02569B),\n    foregroundColor: Colors.white,\n    child: const Icon(Icons.add),\n  ),\n)',
        "Cukup mengisi tiga properti bawaan <code>Scaffold</code> (<code>appBar</code>, <code>body</code>, <code>floatingActionButton</code>), layar berstandar desain Google langsung berdiri rapi."
    ))
    parts.append(ss_fig("ss_06_scaffold_dasar.png", "Screenshot: Hasil render asli kode Scaffold di mesin Flutter 3.50.1."))
    parts.append(table_box(
        ["Istilah Scaffold", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Scaffold</b>", "Widget kerangka dasar 1 halaman layar HP standar desain Android/Material.", "<code>Scaffold( appBar: ..., body: ..., floatingActionButton: ... )</code>."],
            ["<b>AppBar</b>", "Bilah batang judul di bagian paling atas halaman aplikasi.", "<code>appBar: AppBar(backgroundColor: ..., title: const Text('Rangka Layar Scaffold'))</code>."],
            ["<b>Body</b>", "Area kanvas utama di tengah layar tempat seluruh isi aplikasi diletakkan.", "<code>body: const Center(child: Text('Ini Area Body Utama'))</code>."],
            ["<b>FloatingActionButton</b>", "Tombol bulat melayang di sudut kanan bawah untuk aksi cepat (seperti tambah data).", "<code>floatingActionButton: FloatingActionButton(onPressed: () {}, child: const Icon(Icons.add))</code>."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(sec("sec-6-3", "6.3 Widget Tampilan Tetap (StatelessWidget) &amp; Cara Memecah Komponen"))
    parts.append(def_alinea([
        "Menulis ratusan baris kode Widget bertumpuk di dalam satu fungsi <code>build()</code> akan membuat layarmu cepat berantakan dan sulit dibaca. Supaya kode tetap rapi dan bagian kartu yang sama bisa dipakai ulang berkali-kali, kita membungkus komponen berpenampilan tetap ke dalam class turunan <code>StatelessWidget</code>—yaitu jenis Widget statis yang isi gambarnya tidak berubah sendiri setelah dilukis di layar.",
    ]))
    parts.append(code_box(
        "Dart: Membuat komponen ulang pakai KartuSapaan berbasis StatelessWidget",
        'class KartuSapaan extends StatelessWidget {\n  final String nama;\n  final String peran;\n\n  const KartuSapaan({\n    super.key,\n    required this.nama,\n    required this.peran,\n  });\n\n  @override\n  Widget build(BuildContext context) {\n    return Card(\n      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),\n      child: ListTile(\n        leading: CircleAvatar(\n          backgroundColor: const Color(0xFF02569B),\n          foregroundColor: Colors.white,\n          child: Text(nama[0]),\n        ),\n        title: Text(nama, style: const TextStyle(fontWeight: FontWeight.bold)),\n        subtitle: Text(peran),\n      ),\n    );\n  }\n}\n\n// Memanggil dua kartu sekaligus di dalam body Scaffold:\n// Column(children: [KartuSapaan(nama: \'Rina Putri\', peran: \'Mahasiswa Informatika\'), KartuSapaan(nama: \'Budi Santoso\', peran: \'Pemula Belajar Flutter\')])',
        allow_break=True
    ))
    parts.append(ss_fig("ss_06_kartu_sapaan.png", "Screenshot: Dua kartu anggota dirender langsung dari widget KartuSapaan di atas."))
    parts.append(table_box(
        ["Istilah StatelessWidget", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>StatelessWidget</b>", "Jenis Widget statis (tidak berubah sendiri setelah terlukis di layar) untuk kartu ulang pakai.", "<code>class KartuSapaan extends StatelessWidget { ... }</code>."],
            ["<b><code>extends</code></b>", "Kata kunci pewarisan agar class kita mendapat kemampuan lengkap Widget Flutter.", "Kata <code>extends</code> di antara <code>KartuSapaan</code> dan <code>StatelessWidget</code>."],
            ["<b><code>final</code> &amp; Constructor</b>", "<i>final</i> mengunci data kiriman; <i>Constructor</i> menerima nilai <code>nama</code> &amp; <code>peran</code> dari luar.", "<code>final String nama;</code> lalu <code>const KartuSapaan({super.key, required this.nama, ...});</code>."],
            ["<b><code>@override build()</code></b>", "Fungsi pabrik penggambar tampilan nyata; tanda <code>@override</code> menimpa aturan bawaan.", "<code>@override Widget build(BuildContext context) { return Card(...); }</code>."],
            ["<b><code>Card</code> &amp; <code>ListTile</code></b>", "<i>Card</i> memberi bingkai kartu membulat; <i>ListTile</i> menata rapi ikon bulat kiri + judul + subjudul.", "<code>return Card( child: ListTile(leading: CircleAvatar(...), title: ..., subtitle: ...) );</code>."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-6-4", "6.4 Mengenal BuildContext &amp; Kata Kunci const Agar Aplikasi Ringan"))
    parts.append(def_alinea([
        "Dua hal kecil yang selalu muncul di tiap class Widget pemula adalah parameter <code>BuildContext context</code> dan kata kunci <code>const</code>. Anggaplah <code>context</code> seperti kartu alamat GPS milik sebuah Widget di dalam pohon hirarki—berkat alamat itulah ia bisa mengintip warna tema atau ukuran layar induknya; sedangkan kata kunci <code>const</code> menandai Widget mati yang isinya tetap (seperti ikon statis atau teks judul) agar Flutter cukup membuatnya sekali di memori tanpa repot melukis ulang berulang kali.",
    ]))
    parts.append(callout("best", "Kebiasaan Sehat Memasang const", "Jika VS Code memunculkan garis biru tipis bergelombang di bawah widget teks atau ukuran seperti <code>SizedBox(height: 12)</code> dengan pesan <i>Prefer const constructors</i>, arahkan kursor lalu tekan <code>Ctrl + .</code> dan pilih <b>Add const modifier</b> untuk merapikannya seketika."))
    parts.append(code_box(
        "Dart: Wujud penggunaan nyata BuildContext &amp; const dalam kode",
        '// 1. BuildContext dipakai membaca warna tema atau ukuran layar induk:\nfinal warnaUtama = Theme.of(context).colorScheme.primary;\n\n// 2. Kata kunci "const" mengunci widget statis supaya hemat memori:\nconst SizedBox(height: 12),\nconst Text(\'Judul Tetap Tidak Berubah\')'
    ))

    parts.append(ringkasan_bab(6, [
        "Hampir setiap komponen tampilan, jarak ruang, hingga pengatur posisi di Flutter berbentuk <b>Widget</b> yang tersusun sebagai <i>Widget Tree</i>.",
        "<code>MaterialApp</code> menampung konfigurasi global aplikasi, sedangkan <code>Scaffold</code> menyiapkan kerangka visual satu layar HP (AppBar, Body, FAB).",
        "Gunakan <code>StatelessWidget</code> untuk komponen statis yang dapat dipakai ulang serta gunakan <code>const</code> pada Widget tetap demi efisiensi memori."
    ]))
    parts.append(latihan_bab(6, [
        "Apa peran masing-masing properti <code>appBar</code>, <code>body</code>, dan <code>floatingActionButton</code> di dalam <code>Scaffold</code>?",
        "Mengapa memecah bagian kartu yang muncul berulang kali menjadi class <code>StatelessWidget</code> tersendiri jauh lebih baik daripada menyalin-tempel kodenya?"
    ], "Buat class <code>StatelessWidget</code> sederhana bernama <code>KartuMatkul</code> yang menerima <code>namaMatkul</code> dan <code>jamKuliah</code>, lalu panggil tiga kali ke bawah di dalam <code>Column</code>!"))
    parts.append(chapter_close())

    # ==================== BAB 7 ====================
    parts.append(chapter_open(
        7,
        "Tata Letak Dasar (Container, Row, Column, &amp; Stack)",
        [
            "Memiliki tombol serta teks bagus belum cukup bila posisinya bertabrakan atau menempel rapat ke tepi layar HP. Di bab ini kita menguasai lima jurus tata letak paling vital di dunia Flutter supaya antarmukamu tersusun proporsional dan bebas dari error garis belang kuning-hitam."
        ]
    ))

    parts.append(sec("sec-7-1", "7.1 Mengatur Kotak, Garis, Padding, &amp; Margin dengan Container"))
    parts.append(def_alinea([
        "Ibarat kotak kemasan serbaguna, widget <code>Container</code> memampukan kamu memberi warna latar, garis pinggir membulat, bantalan ruang di dalam bingkai (<i>padding</i>), serta jarak pemisah terhadap kotak tetangga di luar bingkai (<i>margin</i>). Bila kamu cuma memerlukan ruang kosong pemisah tanpa warna maupun bingkai sama sekali, pakai saja widget super ringan <code>SizedBox(width: ..., height: ...)</code> agar memori ponsel makin hemat.",
    ]))
    parts.append(illus_fig("bab4_container_stack.jpg", "Gambar: Analogi Box Model (Margin luar, Border garis, Padding dalam, Content) pada Container serta lapis tumpukan 3D Stack.", max_h="62mm"))
    parts.append(code_box(
        "Dart: Membuat kotak berbingkai, sudut lengkung, margin, dan padding",
        'Container(\n  margin: const EdgeInsets.all(20),\n  padding: const EdgeInsets.all(18),\n  decoration: BoxDecoration(\n    color: const Color(0xFFE0F2FE),\n    border: Border.all(color: const Color(0xFF02569B), width: 2),\n    borderRadius: BorderRadius.circular(14),\n  ),\n  child: const Column(\n    mainAxisSize: MainAxisSize.min,\n    children: [\n      Text(\n        \'Kotak Container Rapi\',\n        style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Color(0xFF0F172A)),\n      ),\n      SizedBox(height: 6),\n      Text(\n        \'Padding di dalam garis, Margin di luar kotak\',\n        textAlign: TextAlign.center,\n        style: TextStyle(color: Color(0xFF334155)),\n      ),\n    ],\n  ),\n)',
        "Perhatian penting: bila <code>Container</code> memakai properti <code>decoration: BoxDecoration(...)</code>, warna <code>color</code> wajib ditaruh <b>di dalam</b> <code>BoxDecoration</code>, tidak boleh langsung di luar agar tidak error!"
    ))
    parts.append(ss_fig("ss_07_container_box.png", "Screenshot: Hasil render nyata kotak Container lengkap margin luar dan padding dalam."))
    parts.append(table_box(
        ["Istilah Tata Letak Kotak", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Container</b>", "Kotak pembungkus fleksibel penyedia warna latar, garis pinggir, bantalan dalam, dan jarak luar.", "<code>Container( margin: ..., padding: ..., decoration: ..., child: ... )</code>."],
            ["<b>Margin vs Padding</b>", "<i>Margin</i> jarak di luar bingkai kotak; <i>Padding</i> jarak bantalan di dalam antara garis dengan teks.", "<code>margin: const EdgeInsets.all(20)</code> dan <code>padding: const EdgeInsets.all(18)</code>."],
            ["<b>EdgeInsets</b>", "Aturan takaran jarak empat sisi (<code>.all(20)</code> semua sisi, <code>.symmetric(horizontal: 16)</code> kiri-kanan).", "<code>EdgeInsets.all(20)</code>."],
            ["<b>BoxDecoration</b>", "Pengatur hiasan visual kotak: warna isi, garis tepi <code>Border.all</code>, dan sudut tumpul <code>BorderRadius</code>.", "<code>decoration: BoxDecoration(color: ..., border: Border.all(...), borderRadius: BorderRadius.circular(14))</code>."],
            ["<b>SizedBox</b>", "Kotak pengganjal kosong tanpa warna untuk memberi celah spasi ringan antar-widget.", "<code>const SizedBox(height: 6)</code> di antara kedua baris <code>Text</code>."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-7-2", "7.2 Menjajarkan Elemen Mendatar (Row) &amp; Menurun (Column)"))
    parts.append(def_alinea([
        "Sebagian besar tata letak layar aplikasi terdiri dari gabungan dua baris arah: menjajarkan komponen ke samping seperti gantungan baju menggunakan widget <code>Row</code> (sumbu utama mendatar dari kiri ke kanan), dan menyusun komponen ke bawah seperti rak buku bertingkat menggunakan widget <code>Column</code> (sumbu utama tegak dari atas ke bawah). Kedua pengatur posisi ini memiliki properti sakti <code>mainAxisAlignment</code> (perataan arah utama) dan <code>crossAxisAlignment</code> (perataan arah silang) yang menolong kita menata jarak antar-anak dengan rapi.",
    ]))
    parts.append(illus_fig("bab3_row_column.jpg", "Gambar: Perbandingan sumbu utama horizontal Row (gantungan baju) dengan sumbu vertikal Column (rak buku).", max_h="60mm"))
    parts.append(code_box(
        "Dart: Menu navigasi 3 kolom merata memadukan Row &amp; Column",
        'Card(\n  child: Padding(\n    padding: const EdgeInsets.symmetric(vertical: 18, horizontal: 12),\n    child: Row(\n      mainAxisAlignment: MainAxisAlignment.spaceAround,\n      children: [\n        tombolMenu(Icons.home, \'Beranda\'),\n        tombolMenu(Icons.menu_book, \'Materi\'),\n        tombolMenu(Icons.person, \'Profil\'),\n      ],\n    ),\n  ),\n)\n\n// Fungsi bantu agar kode ikon + label di bawahnya rapi:\nWidget tombolMenu(IconData ikon, String label) {\n  return Column(\n    mainAxisSize: MainAxisSize.min,\n    children: [\n      Icon(ikon, color: const Color(0xFF02569B), size: 28),\n      const SizedBox(height: 6),\n      Text(label, style: const TextStyle(fontWeight: FontWeight.w500)),\n    ],\n  );\n}',
        allow_break=True
    ))
    parts.append(ss_fig("ss_07_row_column.png", "Screenshot: Tiga tombol ikon+teks terbagi rata menggunakan Row (spaceAround) dan Column."))
    parts.append(table_box(
        ["Istilah Row &amp; Column", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Row (Mendatar)</b>", "Menjajar beberapa widget ke samping (kiri ke kanan) lewat daftar <code>children: [...]</code>.", "<code>Row( mainAxisAlignment: MainAxisAlignment.spaceAround, children: [...] )</code>."],
            ["<b>Column (Menurun)</b>", "Menumpuk beberapa widget ke bawah (atas ke bawah) di dalam daftar <code>children: [...]</code>.", "<code>Column( mainAxisSize: MainAxisSize.min, children: [Icon(...), Text(...)] )</code>."],
            ["<b>MainAxisAlignment</b>", "Cara meratakan anak di sepanjang arah utama (<code>spaceAround</code>, <code>spaceBetween</code>, <code>center</code>, <code>start</code>).", "<code>mainAxisAlignment: MainAxisAlignment.spaceAround</code> (membagi jarak sela sama rata)."],
            ["<b>MainAxisSize.min</b>", "Memerintah <code>Column</code> menyusut setinggi isi kontennya saja alih-alih memenuhi seluruh layar.", "<code>mainAxisSize: MainAxisSize.min</code> di awal <code>Column</code>."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-7-3", "7.3 Membagi Ruang Proporsional dengan Expanded, Flexible, &amp; Spacer"))
    parts.append(def_alinea([
        "Pernah melihat tombol atau kalimat panjang di dalam <code>Row</code> mendadak menabrak pinggir layar kanan? Karena ukuran tiap layar HP berbeda-beda, mematok lebar angka piksel mati sering membuat layout sempit di HP kecil. Widget pembungkus <code>Expanded</code> secara pintar menyuruh anak di dalam <code>Row</code> atau <code>Column</code> menyita seluruh sisa ruang yang tersedia secara otomatis (dan dapat dibagi rasio memakai properti <code>flex: 2</code> vs <code>flex: 1</code>), sementara <code>Spacer()</code> mengisi rongga kosong untuk mendorong widget lain ke ujung berlawanan.",
    ]))
    parts.append(code_box(
        "Dart: Pembagian rasio lebar dengan Expanded (flex) &amp; pemisah Spacer()",
        'Row(\n  children: [\n    Expanded(\n      flex: 2, // Mengambil 2 bagian (2/3 sisa lebar)\n      child: ElevatedButton(onPressed: () {}, child: const Text(\'Simpan\')),\n    ),\n    const SizedBox(width: 8),\n    Expanded(\n      flex: 1, // Mengambil 1 bagian (1/3 sisa lebar)\n      child: OutlinedButton(onPressed: () {}, child: const Text(\'Batal\')),\n    ),\n  ],\n)\n\n// Contoh Spacer mendorong widget kanan menjauh ke pojok kanan:\n// Row(children: [Text(\'Judul Kiri\'), Spacer(), Icon(Icons.settings)])'
    ))
    parts.append(table_box(
        ["Istilah Proporsional", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Expanded</b>", "Memaksa widget anak memuai mengisi seluruh sisa tempat kosong agar tak meluber (overflow).", "<code>Expanded( flex: 2, child: ElevatedButton(...) )</code>."],
            ["<b>Properti <code>flex</code></b>", "Angka perbandingan jatah pembagian ruang di antara sesama widget <code>Expanded</code>.", "<code>flex: 2</code> dibanding <code>flex: 1</code> artinya tombol kiri 2 kali lebih lebar daripada kanan."],
            ["<b>Spacer()</b>", "Rongga pegas tak terlihat yang mendorong widget sebelum dan sesudahnya ke ujung berlawanan.", "<code>const Spacer()</code> di antara dua widget di dalam <code>children: [...]</code>."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-7-4", "7.4 Menumpuk Elemen Berlapis Memakai Stack &amp; Positioned"))
    parts.append(def_alinea([
        "Tidak semua elemen harus duduk berdampingan—kadang kita ingin menempelkan label kuning bertuliskan <i>BARU</i> tepat mengambang di pojok kanan atas foto produk. Tugas menumpuk Widget berlapis-lapis seperti lembaran stiker transparan dari belakang ke depan dijalankan oleh <code>Stack</code> bersama pengatur koordinat pojok <code>Positioned(top: ..., right: ...)</code>.",
    ]))
    parts.append(code_box(
        "Dart: Kartu kelas dengan lencana BARU mengambang di pojok kanan atas",
        'Stack(\n  children: [\n    Container(\n      width: 280,\n      height: 130,\n      padding: const EdgeInsets.all(18),\n      decoration: BoxDecoration(\n        color: const Color(0xFF02569B),\n        borderRadius: BorderRadius.circular(14),\n      ),\n      child: const Column(\n        crossAxisAlignment: CrossAxisAlignment.start,\n        mainAxisAlignment: MainAxisAlignment.end,\n        children: [\n          Text(\'Kelas Flutter Pemula\', style: TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold)),\n          SizedBox(height: 4),\n          Text(\'Belajar tata letak langkah demi langkah\', style: TextStyle(color: Colors.white70)),\n        ],\n      ),\n    ),\n    Positioned(\n      top: 12,\n      right: 12,\n      child: Container(\n        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),\n        decoration: BoxDecoration(color: Colors.amber, borderRadius: BorderRadius.circular(20)),\n        child: const Text(\'BARU\', style: TextStyle(fontSize: 11, fontWeight: FontWeight.bold)),\n      ),\n    ),\n  ],\n)',
        allow_break=True
    ))
    parts.append(ss_fig("ss_07_stack_badge.png", "Screenshot: Hasil render asli kode Stack dan Positioned lencana BARU."))
    parts.append(table_box(
        ["Istilah Lapis 3D", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Stack</b>", "Pembungkus penumpuk beberapa widget berlapis (anak ke-1 paling belakang, anak berikutnya di atasnya).", "<code>Stack( children: [ Container(...), Positioned(...) ] )</code>."],
            ["<b>Positioned</b>", "Penentu koordinat jarak pasti terhadap tepi kotak induk <code>Stack</code> (atas, kanan, bawah, kiri).", "<code>Positioned( top: 12, right: 12, child: ... )</code> meletakkan lencana kuning di pojok kanan atas."],
            ["<b>CrossAxisAlignment</b>", "Pengatur perataan sumbu menyilang (pada <code>Column</code> mengatur rata kiri/tengah/kanan).", "<code>crossAxisAlignment: CrossAxisAlignment.start</code> (membuat teks rata kiri)."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-7-5", "7.5 Mengatasi Error Klasik Garis Belang Kuning-Hitam (Overflow)"))
    parts.append(def_alinea([
        "Setiap pembuat aplikasi Flutter pemula cepat atau lambat pasti berjumpa garis belang kuning-hitam bertuliskan <i>A RenderFlex overflowed by XX pixels</i>. Tanda peringatan tersebut sebenarnya teman yang ramah: Flutter sedang memberi tahu bahwa isi teks atau formulirmu lebih lebar atau lebih tinggi daripada sisa tempat di layar HP.",
    ]))
    parts.append(code_box(
        "Dart: Cara memperbaiki overflow mendatar (pakai Expanded) dan menurun (pakai ScrollView)",
        '// 1. Mengatasi teks terpotong di kanan Row:\nRow(\n  children: [\n    const Icon(Icons.info),\n    const SizedBox(width: 8),\n    // Bungkus Text panjang dalam Expanded agar otomatis turun baris (wrap)!\n    const Expanded(child: Text(\'Kalimat pengumuman panjang yang aman dari overflow di layar kecil.\')),\n  ],\n)\n\n// 2. Mengatasi overflow vertikal (saat keyboard muncul atau layar sempit):\nSingleChildScrollView(\n  child: Column(\n    children: [ /* Isi halaman panjang agar bisa digulir mulus ke bawah */ ],\n  ),\n)'
    ))

    parts.append(ringkasan_bab(7, [
        "Gunakan <code>Container</code> untuk menghias kotak (warna, border, padding, margin) dan <code>SizedBox</code> bila hanya membutuhkan jarak kosong.",
        "<code>Row</code> menjajar ke samping, <code>Column</code> ke bawah, <code>Expanded</code> mengisi sisa ruang aman dari overflow, dan <code>Stack</code> menumpuk elemen berlapis.",
        "Bila muncul garis belang kuning-hitam (<i>RenderFlex overflow</i>), bungkus anak <code>Row</code> dengan <code>Expanded</code> atau bungkus <code>Column</code> tinggi dengan <code>SingleChildScrollView</code>."
    ]))
    parts.append(latihan_bab(7, [
        "Kesalahan apa yang terjadi apabila kamu memberi <code>color: Colors.blue</code> tepat di luar padahal <code>BoxDecoration</code> juga sudah dipasang pada <code>Container</code> yang sama?",
        "Sebutkan penyebab error <i>RenderFlex overflowed by 42 pixels on the right</i> saat menaruh teks panjang di dalam <code>Row</code> serta solusi satu widget untuk membenahinya!"
    ], "Buat satu banner promo menggunakan <code>Stack</code> berisi kartu gradasi warna favoritmu serta lencana diskon bertuliskan <code>50% OFF</code> di pojok kiri atas dengan <code>Positioned</code>."))
    parts.append(chapter_close())

    # ==================== BAB 8 ====================
    parts.append(chapter_open(
        8,
        "Widget Inti Antarmuka: Teks, Gambar, Ikon, &amp; Tombol",
        [
            "Setelah kerangka tata letak rapi berdiri, saatnya mengisi panggung layar dengan konten sesungguhnya: huruf yang enak dibaca, ikon bermakna, foto dari folder proyek lokal, tombol aksi berbeda gaya, hingga merangkai sebuah komponen kartu identitas lengkap."
        ]
    ))

    parts.append(sec("sec-8-1", "8.1 Menata Huruf Rapi Memakai Text &amp; TextStyle"))
    parts.append(def_alinea([
        "Meskipun widget <code>Text</code> tampak amat sederhana, kejelasan membaca aplikasi ponsel bertumpu pada cara kita mengatur ukuran, ketebalan, serta pencegahan teks kepanjangan yang memotong kartu. Melalui properti <code>style: TextStyle(...)</code>, kamu leluasa mengatur <code>fontSize</code>, <code>fontWeight</code>, warna huruf, jarak spasi baris, hingga memotong aman teks berlebih memakai <code>maxLines: 2</code> lengkap elipsis titik tiga (<code>TextOverflow.ellipsis</code>).",
    ]))
    parts.append(code_box(
        "Dart: Menata gaya huruf dan pemangkasan aman teks panjang",
        'const Text(\n  \'Belajar Merancang Aplikasi Mobile Modern Bersama PERMATA\',\n  maxLines: 2,\n  overflow: TextOverflow.ellipsis,\n  textAlign: TextAlign.left,\n  style: TextStyle(\n    fontSize: 16,\n    fontWeight: FontWeight.bold,\n    color: Color(0xFF0F172A),\n  ),\n)'
    ))
    parts.append(table_box(
        ["Istilah Teks", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>TextStyle</b>", "Objek penyetel tampilan huruf: ukuran, ketebalan, serta warnanya.", "<code>style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: ...)</code>."],
            ["<b>maxLines &amp; overflow</b>", "Membatasi jumlah baris maksimal dan menukar sisa teks berlebih dengan tanda titik tiga (<code>...</code>).", "<code>maxLines: 2, overflow: TextOverflow.ellipsis</code>."],
        ],
        ["23%", "36%", "41%"]
    ))

    parts.append(sec("sec-8-2", "8.2 Menampilkan Ikon &amp; Foto Lokal dengan Pengaturan pubspec.yaml"))
    parts.append(def_alinea([
        "Flutter sudah membekali ratusan ikon vektor tajam bawaan tanpa perlu mengunduh satu gambar pun lewat class <code>Icons</code> (misalnya <code>Icons.favorite</code> atau <code>Icons.school</code>). Namun ketika kamu ingin memajang logo sekolah atau foto ilustrasi dari komputermu sendiri via <code>Image.asset(\"assets/images/logo.png\")</code>, kamu wajib mendaftarkan alamat folder gambar tersebut dulu di file <code>pubspec.yaml</code> supaya ikut terkemas masuk ke dalam aplikasi.",
    ]))
    parts.append(code_box(
        "YAML: Mendaftarkan folder assets di pubspec.yaml (perhatikan 2 spasi tepat!)",
        'flutter:\n  uses-material-design: true\n\n  # Dua spasi di depan "assets:", empat spasi di depan "- assets/..."\n  assets:\n    - assets/images/',
        "Setelah menyimpan <code>pubspec.yaml</code>, tekan tombol simpan atau jalankan <code>flutter pub get</code> lalu <b>Hot Restart (R)</b> agar gambar lokal muncul di aplikasi."
    ))
    parts.append(code_box(
        "Dart: Memanggil ikon vektor bawaan &amp; foto aset lokal di dalam UI",
        '// 1. Ikon vektor bawaan Material (tanpa butuh unduh gambar):\nconst Icon(Icons.school, size: 32, color: Color(0xFF02569B))\n\n// 2. Foto dari folder lokal proyek (wajib didaftarkan di pubspec.yaml dulu):\nImage.asset(\'assets/images/logo.png\', width: 120, fit: BoxFit.contain)'
    ))

    parts.append(sec("sec-8-3", "8.3 Ragam Tombol Aksi: ElevatedButton, OutlinedButton, &amp; TextButton"))
    parts.append(def_alinea([
        "Supaya pengguna langsung tahu mana tombol tindakan paling utama (misalnya <i>Simpan Data</i>) dan mana tombol pendamping (<i>Edit</i> atau <i>Lewati</i>), Material Design 3 menyediakan tiga tingkat penekanan tombol dengan fungsi wajib <code>onPressed: () { ... }</code> sebagai pemicu aksi ketika jempol mengetuknya—bahkan bila ingin menonaktifkan tombol sementara, cukup beri nilai <code>null</code> pada <code>onPressed</code>.",
    ]))
    parts.append(code_box(
        "Dart: Menampilkan tiga variasi tombol di dalam Card",
        'Card(\n  child: Padding(\n    padding: const EdgeInsets.all(16),\n    child: Column(\n      mainAxisSize: MainAxisSize.min,\n      crossAxisAlignment: CrossAxisAlignment.stretch,\n      children: [\n        ElevatedButton.icon(\n          onPressed: () {},\n          icon: const Icon(Icons.save),\n          label: const Text(\'Simpan Data\'),\n        ),\n        const SizedBox(height: 10),\n        OutlinedButton.icon(\n          onPressed: () {},\n          icon: const Icon(Icons.edit),\n          label: const Text(\'Edit Profil\'),\n        ),\n        const SizedBox(height: 6),\n        TextButton(\n          onPressed: () {},\n          child: const Text(\'Lewati Langkah Ini\'),\n        ),\n      ],\n    ),\n  ),\n)',
        allow_break=True
    ))
    parts.append(ss_fig("ss_08_buttons_card.png", "Screenshot: Tiga tombol Material 3 hasil render langsung dari kode Widget di atas."))
    parts.append(table_box(
        ["Istilah Tombol &amp; Aksi", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>ElevatedButton / Outlined / TextButton</b>", "Tiga tingkatan visual tombol (berwarna penuh utama, bergaris pinggir sekunder, teks polos ringan).", "<code>ElevatedButton.icon(...)</code>, <code>OutlinedButton.icon(...)</code>, dan <code>TextButton(...)</code>."],
            ["<b>Callback <code>onPressed: () {}</code></b>", "Fungsi pemicu aksi yang baru berjalan tepat ketika jari mengetuk tombol; jika diisi <code>null</code> tombol jadi nonaktif.", "<code>onPressed: () { /* Kode aksi tombol saat diklik */ }</code>."],
            ["<b><code>crossAxisAlignment: stretch</code></b>", "Memerintah seluruh tombol di dalam <code>Column</code> meregang selebar penuh kartu.", "<code>crossAxisAlignment: CrossAxisAlignment.stretch</code>."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(sec("sec-8-4", "8.4 Studi Kasus Lengkap: Merakit KartuIdentitasMagang"))
    parts.append(def_alinea([
        "Mari kita gabungkan seluruh materi Bab 6–8 ke dalam satu contoh kartu identitas profil profesional lengkap: foto lingkaran avatar di sisi kiri, dua baris teks judul-subjudul tersusun vertikal aman oleh <code>Expanded</code> agar tak pernah menabrak pinggir kanan, serta ikon panah petunjuk di kanan.",
    ]))
    parts.append(code_box(
        "Dart: Widget KartuIdentitasMagang yang kode dan hasilnya identik 100%",
        'Card(\n  elevation: 0,\n  color: Colors.white,\n  shape: RoundedRectangleBorder(\n    borderRadius: BorderRadius.circular(14),\n    side: const BorderSide(color: Color(0xFFCBD5E1)),\n  ),\n  child: const Padding(\n    padding: EdgeInsets.symmetric(horizontal: 16, vertical: 14),\n    child: Row(\n      children: [\n        CircleAvatar(\n          radius: 24,\n          backgroundColor: Color(0xFFE0F2FE),\n          child: Icon(Icons.person, color: Color(0xFF02569B)),\n        ),\n        SizedBox(width: 14),\n        Expanded(\n          child: Column(\n            mainAxisSize: MainAxisSize.min,\n            crossAxisAlignment: CrossAxisAlignment.start,\n            children: [\n              Text(\'Alfiansyah\', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),\n              SizedBox(height: 2),\n              Text(\'Peserta Magang Mobile UI\', style: TextStyle(color: Colors.grey, fontSize: 13)),\n            ],\n          ),\n        ),\n        Icon(Icons.chevron_right, color: Colors.blueGrey),\n      ],\n    ),\n  ),\n)',
        allow_break=True
    ))
    parts.append(ss_fig("ss_08_kartu_magang.png", "Screenshot: Tampilan nyata KartuIdentitasMagang tepat seperti yang ditulis pada kode Dart di atas."))

    parts.append(ringkasan_bab(8, [
        "Gunakan <code>TextStyle</code> bersama <code>maxLines</code> dan <code>TextOverflow.ellipsis</code> menjaga teks panjang tetap rapi.",
        "Gambar lokal di <code>assets/images/</code> wajib didaftarkan terlebih dahulu di file <code>pubspec.yaml</code> sebelum dipanggil memakai <code>Image.asset()</code>.",
        "Bedakan tombol aksi utama (<code>ElevatedButton</code>), sekunder (<code>OutlinedButton</code>), dan halus (<code>TextButton</code>)."
    ]))
    parts.append(latihan_bab(8, [
        "Mengapa mengisi properti <code>onPressed: null</code> membuat sebuah tombol otomatis tampak pudar dan tidak bisa diklik?",
        "Jelaskan langkah apa yang tertinggal jika pemanggilan <code>Image.asset('assets/foto.png')</code> memunculkan pesan merah <i>Unable to load asset</i>!"
    ], "Salin kartu <code>KartuIdentitasMagang</code> di atas lalu ubah isi namanya dengan namamu sendiri dan tambahkan satu <code>ElevatedButton</code> bertuliskan <code>Hubungi Saya</code> tepat di bawah baris tersebut."))
    parts.append(chapter_close())

    # ==================== BAB 9 ====================
    parts.append(chapter_open(
        9,
        "Menampilkan Daftar Banyak Data (ListView &amp; GridView)",
        [
            "Aplikasi nyata jarang hanya memuat satu kartu saja—pasti ada puluhan daftar kontak, katalog barang, atau feed berita yang perlu digulir ke bawah maupun ke samping. Di bab ini kita belajar menampilkan ratusan hingga ribuan item dengan lancar tanpa menghabiskan RAM HP."
        ]
    ))

    parts.append(sec("sec-9-1", "9.1 Mengapa ListView.builder Lebih Aman daripada Column Panjang"))
    parts.append(def_alinea([
        "Bayangkan kamu menaruh seribu buah foto produk sekaligus ke dalam <code>Column</code> di dalam <code>SingleChildScrollView</code>: ponsel terpaksa menggambar seribu kotak sekaligus ke dalam memori RAM walaupun cuma lima kotak yang kelihatan di layar! Untuk menyelesaikannya secara cerdas, Flutter menghadirkan <code>ListView.builder</code> dengan teknologi <i>lazy rendering</i>—ia hanya merender baris yang tampak di kaca layar saat ini serta mendaur ulang kotak tersebut begitu kamu menggeser layar.",
    ]))
    parts.append(illus_fig("bab5_listview_virtualization.jpg", "Gambar: Analogi ban berjalan ListView.builder yang cuma memuat item terlihat di layar demi menjaga RAM tetap hemat.", max_h="62mm"))

    parts.append(sec("sec-9-2", "9.2 Menyusun Daftar Kontak Memakai ListView, Card, &amp; ListTile"))
    parts.append(def_alinea([
        "Menulis baris daftar yang memuat gambar bulat kiri, judul, subjudul, dan ikon panah kanan dari nol berulang kali memang merepotkan; oleh karena itu Material Design menyediakan paket jadi bernama <code>ListTile</code> lengkap garis pemisah tipis <code>Divider</code> dan konstruktor <code>ListView.separated</code>.",
    ]))
    parts.append(code_box(
        "Dart: Daftar kontak rapi dengan ListView.separated &amp; ListTile",
        'final anggota = [\'Rina Putri\', \'Budi Santoso\', \'Dewi Lestari\', \'Andi Wijaya\'];\n\nListView.separated(\n  padding: const EdgeInsets.symmetric(vertical: 8),\n  itemCount: anggota.length,\n  separatorBuilder: (_, __) => const Divider(height: 1),\n  itemBuilder: (context, index) {\n    return ListTile(\n      leading: CircleAvatar(child: Text(anggota[index][0])),\n      title: Text(anggota[index], style: const TextStyle(fontWeight: FontWeight.w600)),\n      subtitle: Text(\'Peserta #${index + 1}\'),\n      trailing: const Icon(Icons.arrow_forward_ios, size: 15),\n    );\n  },\n)',
        "Properti <code>itemCount</code> memberi tahu total jumlah item, sementara <code>itemBuilder</code> otomatis dipanggil dengan nomor urut <code>index</code> (0, 1, 2, ...) saat baris mulai memasuki layar.",
        allow_break=True
    ))
    parts.append(ss_fig("ss_09_listview_kontak.png", "Screenshot: Daftar anggota kelas hasil render nyata ListView.separated dan ListTile."))
    parts.append(table_box(
        ["Istilah Daftar ListView", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>ListView.separated</b>", "Pembuat daftar panjang hemat memori yang otomatis menyelipkan garis pemisah di antara baris.", "<code>ListView.separated( itemCount: ..., separatorBuilder: ..., itemBuilder: ... )</code>."],
            ["<b>itemCount</b>", "Angka penentu berapa banyak total baris yang harus disiapkan daftar.", "<code>itemCount: anggota.length</code> (otomatis menghitung panjang daftar <code>anggota</code> = 4)."],
            ["<b>itemBuilder(context, index)</b>", "Fungsi pabrik pembuat satu baris widget yang menerima nomor urut <code>index</code> (mulai 0, 1, 2...).", "<code>itemBuilder: (context, index) { return ListTile(...); }</code>."],
            ["<b>separatorBuilder &amp; Divider</b>", "Pembuat garis pemisah tipis antarkontak; tanda <code>_</code> dan <code>__</code> artinya parameter tak perlu dipakai.", "<code>separatorBuilder: (_, __) =&gt; const Divider(height: 1)</code>."],
            ["<b>4 Slot ListTile</b>", "Komponen jadi Material berisi slot ikon kiri (<code>leading</code>), judul (<code>title</code>), anak judul (<code>subtitle</code>), dan ikon kanan (<code>trailing</code>).", "<code>ListTile(leading: CircleAvatar(...), title: Text(...), subtitle: ..., trailing: Icon(...))</code>."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(sec("sec-9-3", "9.3 Merangkai Etalase Banyak Kolom Memakai GridView.builder"))
    parts.append(def_alinea([
        "Saat merancang galeri foto atau katalog menu dua kolom berdampingan layaknya aplikasi toko daring, susunan satu baris ke bawah terasa boros tempat. Widget <code>GridView.builder</code> langsung mengatur data menjadi papan kisi berkolom (misalnya 2 kolom) cukup lewat pengatur jarak dan jumlah kolom <code>SliverGridDelegateWithFixedCrossAxisCount</code>.",
    ]))
    parts.append(code_box(
        "Dart: Etalase modul 2 kolom memakai GridView.builder",
        'final modul = [\n  (\'Dasar Dart\', Icons.code),\n  (\'Tata Letak\', Icons.grid_view),\n  (\'State UI\', Icons.bolt),\n  (\'REST API\', Icons.cloud_download),\n];\n\nGridView.builder(\n  padding: const EdgeInsets.all(14),\n  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(\n    crossAxisCount: 2,\n    crossAxisSpacing: 10,\n    mainAxisSpacing: 10,\n    childAspectRatio: 1.4,\n  ),\n  itemCount: modul.length,\n  itemBuilder: (context, i) {\n    return Card(\n      child: Column(\n        mainAxisAlignment: MainAxisAlignment.center,\n        children: [\n          Icon(modul[i].$2, size: 28, color: const Color(0xFF02569B)),\n          const SizedBox(height: 8),\n          Text(modul[i].$1, style: const TextStyle(fontWeight: FontWeight.bold)),\n        ],\n      ),\n    );\n  },\n)',
        allow_break=True
    ))
    parts.append(ss_fig("ss_09_gridview_katalog.png", "Screenshot: Tampilan kisi 2 kolom nyata hasil GridView.builder."))
    parts.append(table_box(
        ["Istilah GridView", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>GridView.builder &amp; gridDelegate</b>", "Pembuat papan kotak berkisi yang aturan jumlah dan jarak kolomnya diatur oleh <code>gridDelegate</code>.", "<code>GridView.builder( gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(...) )</code>."],
            ["<b>crossAxisCount &amp; Spacing</b>", "<code>crossAxisCount</code> menetapkan jumlah kolom menyamping; <code>Spacing</code> mengatur sela jarak antarkartu.", "<code>crossAxisCount: 2</code>, <code>crossAxisSpacing: 10</code>, <code>mainAxisSpacing: 10</code>."],
            ["<b>childAspectRatio</b>", "Perbandingan lebar terhadap tinggi tiap kartu (nilai <code>&gt; 1.0</code> membuat kartu lebih melebar datar).", "<code>childAspectRatio: 1.4</code>."],
            ["<b>Tuple Dart (<code>$1</code> &amp; <code>$2</code>)</b>", "Pasangan nilai ringkas dalam kurung <code>('Nama', Icons.code)</code>: item pertama <code>.$1</code>, kedua <code>.$2</code>.", "<code>Icon(modul[i].$2)</code> mengambil ikon, <code>Text(modul[i].$1)</code> mengambil judul."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(ringkasan_bab(9, [
        "Pakailah <code>ListView.builder</code> atau <code>ListView.separated</code> untuk daftar panjang karena merender hemat sesuai area layar (<i>lazy loading</i>).",
        "<code>ListTile</code> mempermudah perakitan baris dengan avatar <code>leading</code>, <code>title</code>, <code>subtitle</code>, dan ikon <code>trailing</code>.",
        "Gunakan <code>GridView.builder</code> untuk galeri kartu atau menu berkolom banyak."
    ]))
    parts.append(latihan_bab(9, [
        "Apa risiko memori bila kita memakai <code>Column</code> biasa untuk menampilkan 500 kartu produk dibandingkan <code>ListView.builder</code>?",
        "Pada <code>GridView.builder</code>, apa fungsi angka pada properti <code>crossAxisCount: 2</code>?"
    ], "Buat aplikasi daftar 5 menu makanan favorit menggunakan <code>ListView.separated</code> dengan nama makanan sebagai <code>title</code> dan harga di <code>subtitle</code>."))
    parts.append(chapter_close())

    # ==================== BAB 10 ====================
    parts.append(chapter_open(
        10,
        "Pewarnaan, Tema Aplikasi (ThemeData), &amp; Material 3",
        [
            "Bayangkan kalau kamu sudah merakit sepuluh halaman memakai warna tombol biru tua satu per satu, lalu suatu hari warna branding komunitas berganti menjadi hijau zamrud—pasti lelah mengganti manual di seratus tempat! Di bab ini kita belajar sistem tema terpusat Material 3 agar keseluruhan wajah aplikasi bisa diganti cukup lewat satu baris konfigurasi."
        ]
    ))

    parts.append(sec("sec-10-1", "10.1 Mengenal Material Design 3 &amp; ColorScheme.fromSeed"))
    parts.append(def_alinea([
        "Desain aplikasi modern bukan lagi menebak-nebak kombinasi dua belas warna berbeda secara acak agar tetap selaras di mata pengguna. Di dalam standar Material Design 3 milik Flutter modern, cukup berikan satu warna bibit utama (<i>seedColor</i>) kepada <code>ColorScheme.fromSeed(...)</code>, maka sistem otomatis meracik seluruh turunan warna serasi mulai dari warna tombol utama, latar kartu lembut, hingga warna teks yang kontras terbaca.",
    ]))
    parts.append(illus_fig("bab6_design_system.jpg", "Gambar: Konsep Design System Material 3—satu warna bibit memancarkan palet serasi mode terang & gelap di seluruh aplikasi.", max_h="62mm"))

    parts.append(sec("sec-10-2", "10.2 Mengaktifkan Mode Terang &amp; Mode Gelap Otomatis"))
    parts.append(def_alinea([
        "Pengguna smartphone masa kini sangat menggemari tampilan Mode Gelap (<i>Dark Mode</i>) saat membaca di malam hari karena jauh lebih nyaman di mata dan menghemat baterai layar OLED. Kamu tinggal menyediakan dua objek tema (<code>theme</code> terang dan <code>darkTheme</code> gelap) di dalam <code>MaterialApp</code> bersama setelan <code>themeMode: ThemeMode.system</code> supaya aplikasimu seketika patuh mengikuti pengaturan tema HP pengguna!",
    ]))
    parts.append(code_box(
        "Dart: Mengaktifkan tema Material 3 Terang &amp; Gelap otomatis dari satu warna bibit",
        'MaterialApp(\n  themeMode: ThemeMode.system, // Ikuti setelan Dark/Light HP otomatis\n  theme: ThemeData(\n    useMaterial3: true,\n    colorScheme: ColorScheme.fromSeed(\n      seedColor: const Color(0xFF02569B),\n      brightness: Brightness.light,\n    ),\n  ),\n  darkTheme: ThemeData(\n    useMaterial3: true,\n    colorScheme: ColorScheme.fromSeed(\n      seedColor: const Color(0xFF02569B),\n      brightness: Brightness.dark,\n    ),\n  ),\n  home: const HalamanBeranda(),\n)'
    ))

    parts.append(sec("sec-10-3", "10.3 Mengambil Warna Tema Terpusat via Theme.of(context)"))
    parts.append(def_alinea([
        "Supaya kartu atau teks bikinanmu otomatis ikut berubah ketika pengguna menyalakan Mode Gelap, hindari mengunci warna tulisan dengan hitam mutlak <code>Colors.black</code> secara mentah-mentah. Biasakan mengambil warna seragam dari induk pohon lewat pemanggilan <code>Theme.of(context).colorScheme</code> atau <code>Theme.of(context).textTheme</code> sehingga setiap teks tetap jelas dibaca baik di latar putih maupun latar gelap.",
    ]))
    parts.append(code_box(
        "Dart: Membaca warna utama dan gaya judul langsung dari tema aktif",
        '// Di dalam metode Widget build(BuildContext context):\nfinal skema = Theme.of(context).colorScheme;\n\nContainer(\n  padding: const EdgeInsets.all(14),\n  color: skema.primaryContainer, // Warna lembut otomatis menyesuaikan terang/gelap\n  child: Text(\n    \'Kartu Mengikuti Tema!\',\n    style: TextStyle(color: skema.onPrimaryContainer, fontWeight: FontWeight.bold),\n  ),\n)'
    ))
    parts.append(table_box(
        ["Istilah Tema &amp; Warna", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>ThemeData &amp; ColorScheme.fromSeed</b>", "Resep racikan otomatis seluruh palet warna harmonis cukup bermodal 1 warna bibit awal.", "<code>ColorScheme.fromSeed(seedColor: const Color(0xFF02569B), brightness: ...)</code>."],
            ["<b>ThemeMode.system</b>", "Menghormati otomatis apakah HP pengguna sedang dalam Mode Terang atau Mode Gelap.", "<code>themeMode: ThemeMode.system</code> di dalam <code>MaterialApp</code>."],
            ["<b>Theme.of(context).colorScheme</b>", "Mengambil palet warna yang sedang aktif lewat alamat pohon <code>context</code> agar seragam di semua halaman.", "<code>final skema = Theme.of(context).colorScheme;</code> lalu memakai <code>skema.primaryContainer</code>."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(ringkasan_bab(10, [
        "<code>ColorScheme.fromSeed(seedColor: ...)</code> otomatis menghasilkan palet warna harmonis berstandar Material Design 3.",
        "Mengisi <code>theme</code>, <code>darkTheme</code>, dan <code>themeMode: ThemeMode.system</code> membuat aplikasi menghormati pengaturan tema HP pengguna.",
        "Membaca warna lewat <code>Theme.of(context).colorScheme</code> menjamin aplikasi konsisten tanpa menulis warna keras manual."
    ]))
    parts.append(latihan_bab(10, [
        "Apa keuntungan memakai <code>ColorScheme.fromSeed</code> dibanding menulis kode warna heksadesimal satu-satu di setiap halaman?",
        "Mengapa memakai <code>Colors.black</code> keras untuk warna teks sering membuat tulisan hilang tak terbaca ketika pengguna mengaktifkan Dark Mode?"
    ], "Terapkan <code>theme</code> terang dan <code>darkTheme</code> biru keunguan pada proyek latihanmu lalu uji beralih Dark Mode di pengaturan HP atau tombol tema Emulator."))
    parts.append(chapter_close())

    # ==================== BAB 11 ====================
    parts.append(chapter_open(
        11,
        "Berpindah Antarlayar Menggunakan Navigasi (Navigator)",
        [
            "Sebuah aplikasi tentu tidak hanya terdiri dari satu halaman tunggal—dari halaman Beranda pengguna mengetuk item untuk masuk ke Detail, lalu menekan tombol Kembali untuk pulang. Di bab ini kita menguasai mekanisme tumpukan layar menggunakan Navigator."
        ]
    ))

    parts.append(sec("sec-11-1", "11.1 Konsep Tumpukan Layar: Navigator.push() &amp; Navigator.pop()"))
    parts.append(def_alinea([
        "Bayangkan sedang menumpuk piring bersih atau kartu catatan di atas meja makan: untuk membuka layar halaman baru, kita menaruh kartu layar kedua di paling atas tumpukan (<code>Navigator.push</code>), sedangkan untuk kembali ke layar sebelumnya kita tinggal mengangkat kartu teratas tersebut dari tumpukan (<code>Navigator.pop</code>). Sederhananya, tombol panah kiri di AppBar otomatis bekerja layaknya <code>pop()</code> tanpa perlu kamu program ulang!",
    ]))
    parts.append(diag_fig(
        "MEKANISME TUMPUKAN NAVIGASI FLUTTER (STACK)",
        """<div class="diag-row">
          <div class="diag-box" style="flex:1"><div class="diag-box-title">Layar 1: Beranda</div>Dasar tumpukan kartu layar</div>
          <div class="diag-arrow">&rarr; push() &rarr;</div>
          <div class="diag-box green" style="flex:1"><div class="diag-box-title">Layar 2: Detail</div>Menumpuk di atas Beranda</div>
          <div class="diag-arrow">&rarr; pop() &rarr;</div>
          <div class="diag-box amber" style="flex:1"><div class="diag-box-title">Kembali ke Layar 1</div>Layar 2 diangkat pergi</div>
        </div>""",
        "Gambar: Alur perpindahan halaman Navigator Flutter menggunakan prinsip tumpukan kartu (Last In, First Out)."
    ))

    parts.append(sec("sec-11-2", "11.2 Mengirim Data ke Layar Kedua &amp; Mengembalikan Nilai Balik"))
    parts.append(def_alinea([
        "Berpindah halaman jauh lebih berguna bila kita bisa menitipkan data—misalnya mengirim judul barang yang diklik dari layar daftar ke layar detail—cukup dengan melemparkan parameter lewat konstruktor class layar tujuan. Bahkan layar tujuan pun bisa menitipkan pesan balasan balik saat ditutup menggunakan <code>Navigator.pop(context, \"pesan balasan\")</code> yang ditangkap oleh kata kunci <code>await</code>.",
    ]))
    parts.append(code_box(
        "Dart: Berpindah halaman sambil mengirim judul catatan dan menunggu balasan",
        '// Dari Halaman 1 (tombol ditekan):\nElevatedButton(\n  onPressed: () async {\n    final hasil = await Navigator.push(\n      context,\n      MaterialPageRoute(builder: (_) => const LayarDetail(judul: \'Belajar Navigasi\')),\n    );\n    if (hasil != null) print(\'Balasan dari detail: $hasil\');\n  },\n  child: const Text(\'Buka Layar Detail\'),\n)\n\n// Di dalam Layar 2 (LayarDetail):\nclass LayarDetail extends StatelessWidget {\n  final String judul;\n  const LayarDetail({super.key, required this.judul});\n\n  @override\n  Widget build(BuildContext context) {\n    return Scaffold(\n      appBar: AppBar(title: Text(judul)),\n      body: Center(\n        child: ElevatedButton(\n          onPressed: () => Navigator.pop(context, \'Selesai dibaca!\'),\n          child: const Text(\'Kembali dengan Pesan\'),\n        ),\n      ),\n    );\n  }\n}',
        allow_break=True
    ))

    parts.append(sec("sec-11-3", "11.3 Mengenal Named Routes &amp; Pengantar go_router Modern"))
    parts.append(def_alinea([
        "Ketika aplikasi berkembang hingga puluhan halaman, menuliskan <code>MaterialPageRoute(...)</code> panjang di puluhan tombol menjadi kurang praktis. Untuk alamat halaman yang terorganisir, Flutter mengizinkan pendaftaran peta nama rute sederhana seperti <code>'/profil'</code> di <code>MaterialApp</code>, dan untuk aplikasi produksi besar (terutama yang mendukung tautan web URL atau <i>Deep Link</i>), komunitas resmi menganjurkan paket pustaka deklaratif bernama <code>go_router</code>.",
    ]))
    parts.append(code_box(
        "Dart: Mendaftarkan Named Routes sederhana &amp; membukanya dengan pushNamed",
        'MaterialApp(\n  initialRoute: \'/\',\n  routes: {\n    \'/\': (_) => const HalamanBeranda(),\n    \'/profil\': (_) => const HalamanProfil(),\n  },\n)\n\n// Berpindah ke halaman profil cukup menyebut namanya:\n// Navigator.pushNamed(context, \'/profil\');'
    ))
    parts.append(table_box(
        ["Istilah Navigasi", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Navigator.push &amp; MaterialPageRoute</b>", "Mendorong layar baru ke puncak tumpukan dengan animasi geser standar Android/iOS.", "<code>Navigator.push(context, MaterialPageRoute(builder: (_) =&gt; const LayarDetail(...)))</code>."],
            ["<b>Navigator.pop</b>", "Menutup layar teratas (pulang ke layar sebelumnya) sambil opsional membawa pesan balasan.", "<code>Navigator.pop(context, 'Selesai dibaca!')</code>."],
            ["<b><code>async</code> &amp; <code>await</code> di Navigasi</b>", "Menunggu hingga layar kedua ditutup memakai <code>pop()</code> sebelum membaca nilai balasannya.", "<code>onPressed: () async { final hasil = await Navigator.push(...); }</code>."],
            ["<b>Named Routes</b>", "Pemberian nama alamat pendek seperti URL untuk memudahkan pemanggilan rute berulang.", "<code>routes: {'/profil': (_) =&gt; const HalamanProfil()}</code> dan <code>pushNamed</code>."],
        ],
        ["25%", "35%", "40%"]
    ))

    parts.append(ringkasan_bab(11, [
        "Navigasi Flutter bekerja layaknya tumpukan kartu: <code>Navigator.push()</code> menumpuk layar baru di atas, <code>Navigator.pop()</code> menutupnya untuk kembali.",
        "Mengirim informasi antarhalaman paling aman dan jelas dilakukan lewat parameter konstruktor class widget tujuan.",
        "Untuk aplikasi besar multi-platform dan Web URL, kelak kamu dapat beralih menggunakan paket resmi <code>go_router</code>."
    ]))
    parts.append(latihan_bab(11, [
        "Apa fungsi pasangan <code>await Navigator.push(...)</code> bersama <code>Navigator.pop(context, nilai)</code>?",
        "Di bagian mana pada class layar kedua kita menyimpan nilai kiriman dari layar pertama?"
    ], "Sambungkan daftar <code>ListTile</code> di Bab 9 agar saat salah satu nama diklik langsung berpindah ke halaman Detail Profil membawa nama serta nomor urut peserta tersebut!"))
    parts.append(chapter_close())

    return "\n".join(parts)
