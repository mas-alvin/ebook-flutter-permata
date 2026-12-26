"""Front matter & Chapters 1-5 for BUKU AJAR FLUTTER PERMATA (Zero-to-Hero Beginner Edition)."""

from helpers import (
    callout,
    chapter_close,
    chapter_open,
    code_box,
    def_alinea,
    diag_fig,
    illus_fig,
    latihan_bab,
    orig_fig,
    ringkasan_bab,
    sec,
    ss_fig,
    table_box,
    term_box,
)


def build_front_matter(toc_pages: dict[str, str] | None = None) -> str:
    p = toc_pages or {}

    def pg(key: str) -> str:
        return p.get(key, "00")

    def toc_row(key: str, label: str, is_ch: bool = False) -> str:
        cls = "toc-row toc-ch" if is_ch else "toc-row toc-sub"
        return (
            f'<a class="{cls}" href="#{key}">'
            f'<span class="toc-title">{label}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-pg">{pg(key)}</span>'
            f"</a>"
        )

    toc_entries = "\n".join([
        toc_row("hak-cipta", "KETENTUAN HAK CIPTA", True),
        toc_row("kata-pengantar", "KATA PENGANTAR", True),
        toc_row("daftar-isi", "DAFTAR ISI", True),

        toc_row("bab-1", "BAB 1 Mengenal Dunia Aplikasi Mobile &amp; Keajaiban Flutter", True),
        toc_row("sec-1-1", "1.1 Mengapa Aplikasi HP Dibangun Berbeda &amp; Apa Itu Flutter?"),
        toc_row("sec-1-2", "1.2 Kamus Istilah Dasar Aplikasi Mobile untuk Pemula Nol"),
        toc_row("sec-1-3", "1.3 Mengenal Bahasa Dart &amp; Cara Kerja Hot Reload vs Rilis Cepat"),
        toc_row("sec-1-4", "1.4 Mengenal Arsitektur Flutter (Framework, Engine, &amp; Embedder)"),
        toc_row("ringkasan-1", "Ringkasan Bab 1"),
        toc_row("latihan-1", "Latihan Bab 1"),

        toc_row("bab-2", "BAB 2 Belajar Dasar Pemrograman Dart dari Nol Mutlak", True),
        toc_row("sec-2-1", "2.1 Program Pertama: Memahami main() dan Perintah print()"),
        toc_row("sec-2-2", "2.2 Variabel (Kotak Data) &amp; Tipe Data Dasar (String, int, bool)"),
        toc_row("sec-2-3", "2.3 Logika Keputusan (if / else) &amp; Perulangan (for)"),
        toc_row("sec-2-4", "2.4 Mengolah Daftar Data (List, Map) &amp; Membuat Fungsi"),
        toc_row("sec-2-5", "2.5 Mengenal Class (Cetakan Kue), Objek, &amp; Null Safety (? / ??)"),
        toc_row("ringkasan-2", "Ringkasan Bab 2"),
        toc_row("latihan-2", "Latihan Bab 2"),

        toc_row("bab-3", "BAB 3 Persiapan Laptop &amp; Instalasi Flutter Step-by-Step", True),
        toc_row("sec-3-1", "3.1 Memeriksa Spesifikasi Laptop (RAM, SSD, &amp; Virtualisasi)"),
        toc_row("sec-3-2", "3.2 Instalasi di Windows: Git, Ekstrak C:\\src\\flutter, &amp; PATH"),
        toc_row("sec-3-3", "3.3 Instalasi Flutter di Linux &amp; Akselerasi KVM Emulator"),
        toc_row("sec-3-4", "3.4 Membaca Hasil Pemeriksaan Kesehatan via flutter doctor"),
        toc_row("ringkasan-3", "Ringkasan Bab 3"),
        toc_row("latihan-3", "Latihan Bab 3"),

        toc_row("bab-4", "BAB 4 Mengatur VS Code, Emulator, &amp; Menghubungkan HP Asli", True),
        toc_row("sec-4-1", "4.1 Memasang Extension Wajib Flutter &amp; Dart di VS Code"),
        toc_row("sec-4-2", "4.2 Mengaktifkan Garis Pemandu Widget (UI Guides) &amp; settings.json"),
        toc_row("sec-4-3", "4.3 Menghubungkan Ponsel Android Sendiri (USB Debugging)"),
        toc_row("sec-4-4", "4.4 Menyiapkan Android Emulator &amp; Memilih Perangkat Target"),
        toc_row("ringkasan-4", "Ringkasan Bab 4"),
        toc_row("latihan-4", "Latihan Bab 4"),

        toc_row("bab-5", "BAB 5 Proyek Flutter Pertamaku &amp; Anatomi Folder Proyek", True),
        toc_row("sec-5-1", "5.1 Membuat Proyek Perdana dengan flutter create &amp; flutter run"),
        toc_row("sec-5-2", "5.2 Peta Folder Proyek: lib/main.dart, pubspec.yaml, &amp; Lainnya"),
        toc_row("sec-5-3", "5.3 Perbedaan Hot Reload (r), Hot Restart (R), dan Stop (q)"),
        toc_row("sec-5-4", "5.4 Praktik Kilat: Menulis Aplikasi Pertamaku &quot;Halo, Permata!&quot;"),
        toc_row("ringkasan-5", "Ringkasan Bab 5"),
        toc_row("latihan-5", "Latihan Bab 5"),

        toc_row("bab-6", "BAB 6 Memahami Widget: Balok Lego Penyusun Layar Flutter", True),
        toc_row("sec-6-1", "6.1 Filosofi &quot;Semua Adalah Widget&quot; &amp; Membaca Pohon Widget"),
        toc_row("sec-6-2", "6.2 Rangka Utama Satu Layar: MaterialApp &amp; Scaffold"),
        toc_row("sec-6-3", "6.3 Widget Tampilan Tetap (StatelessWidget) &amp; Cara Memecah Komponen"),
        toc_row("sec-6-4", "6.4 Mengenal BuildContext &amp; Kata Kunci const Agar Aplikasi Ringan"),
        toc_row("ringkasan-6", "Ringkasan Bab 6"),
        toc_row("latihan-6", "Latihan Bab 6"),

        toc_row("bab-7", "BAB 7 Tata Letak Dasar (Container, Row, Column, &amp; Stack)", True),
        toc_row("sec-7-1", "7.1 Mengatur Kotak, Garis, Padding, &amp; Margin dengan Container"),
        toc_row("sec-7-2", "7.2 Menjajarkan Elemen Mendatar (Row) &amp; Menurun (Column)"),
        toc_row("sec-7-3", "7.3 Membagi Ruang Proporsional dengan Expanded, Flexible, &amp; Spacer"),
        toc_row("sec-7-4", "7.4 Menumpuk Elemen Berlapis Memakai Stack &amp; Positioned"),
        toc_row("sec-7-5", "7.5 Mengatasi Error Klasik Garis Belang Kuning-Hitam (Overflow)"),
        toc_row("ringkasan-7", "Ringkasan Bab 7"),
        toc_row("latihan-7", "Latihan Bab 7"),

        toc_row("bab-8", "BAB 8 Widget Inti Antarmuka: Teks, Gambar, Ikon, &amp; Tombol", True),
        toc_row("sec-8-1", "8.1 Menata Huruf Rapi Memakai Text &amp; TextStyle"),
        toc_row("sec-8-2", "8.2 Menampilkan Ikon &amp; Foto Lokal dengan Pengaturan pubspec.yaml"),
        toc_row("sec-8-3", "8.3 Ragam Tombol Aksi: ElevatedButton, OutlinedButton, &amp; TextButton"),
        toc_row("sec-8-4", "8.4 Studi Kasus Lengkap: Merakit KartuIdentitasMagang"),
        toc_row("ringkasan-8", "Ringkasan Bab 8"),
        toc_row("latihan-8", "Latihan Bab 8"),

        toc_row("bab-9", "BAB 9 Menampilkan Daftar Banyak Data (ListView &amp; GridView)", True),
        toc_row("sec-9-1", "9.1 Mengapa ListView.builder Lebih Aman daripada Column Panjang"),
        toc_row("sec-9-2", "9.2 Menyusun Daftar Kontak Memakai ListView, Card, &amp; ListTile"),
        toc_row("sec-9-3", "9.3 Merangkai Etalase Banyak Kolom Memakai GridView.builder"),
        toc_row("ringkasan-9", "Ringkasan Bab 9"),
        toc_row("latihan-9", "Latihan Bab 9"),

        toc_row("bab-10", "BAB 10 Pewarnaan, Tema Aplikasi (ThemeData), &amp; Material 3", True),
        toc_row("sec-10-1", "10.1 Mengenal Material Design 3 &amp; ColorScheme.fromSeed"),
        toc_row("sec-10-2", "10.2 Mengaktifkan Mode Terang &amp; Mode Gelap Otomatis"),
        toc_row("sec-10-3", "10.3 Mengambil Warna Tema Terpusat via Theme.of(context)"),
        toc_row("ringkasan-10", "Ringkasan Bab 10"),
        toc_row("latihan-10", "Latihan Bab 10"),

        toc_row("bab-11", "BAB 11 Berpindah Antarlayar Menggunakan Navigasi (Navigator)", True),
        toc_row("sec-11-1", "11.1 Konsep Tumpukan Layar: Navigator.push() &amp; Navigator.pop()"),
        toc_row("sec-11-2", "11.2 Mengirim Data ke Layar Kedua &amp; Mengembalikan Nilai Balik"),
        toc_row("sec-11-3", "11.3 Mengenal Named Routes &amp; Pengantar go_router Modern"),
        toc_row("ringkasan-11", "Ringkasan Bab 11"),
        toc_row("latihan-11", "Latihan Bab 11"),

        toc_row("bab-12", "BAB 12 Aplikasi Interaktif: StatefulWidget &amp; setState()", True),
        toc_row("sec-12-1", "12.1 Memahami State: Rumus Emas UI Berubah Saat Data Berubah"),
        toc_row("sec-12-2", "12.2 Cara Kerja setState() &amp; Siklus Hidup initState hingga dispose"),
        toc_row("sec-12-3", "12.3 Aplikasi Praktik: Daftar Tugas Harian Interaktif (To-Do)"),
        toc_row("ringkasan-12", "Ringkasan Bab 12"),
        toc_row("latihan-12", "Latihan Bab 12"),

        toc_row("bab-13", "BAB 13 Formulir Masukan Pengguna (TextField, Form, &amp; Validasi)", True),
        toc_row("sec-13-1", "13.1 Membaca Ketikan Pengguna via TextField &amp; TextEditingController"),
        toc_row("sec-13-2", "13.2 Mengamankan Isian Memakai TextFormField, Form, &amp; Validasi"),
        toc_row("sec-13-3", "13.3 Menggunakan Checkbox, Switch, &amp; DropdownButton"),
        toc_row("ringkasan-13", "Ringkasan Bab 13"),
        toc_row("latihan-13", "Latihan Bab 13"),

        toc_row("bab-14", "BAB 14 Mengambil Data Internet (REST API) &amp; Simpan Lokal", True),
        toc_row("sec-14-1", "14.1 Menambah Pustaka Tambahan dari pub.dev (http &amp; shared_preferences)"),
        toc_row("sec-14-2", "14.2 Mengambil Data JSON Internet Menggunakan async &amp; FutureBuilder"),
        toc_row("sec-14-3", "14.3 Menyimpan Pengaturan Lokal Permanen via SharedPreferences"),
        toc_row("ringkasan-14", "Ringkasan Bab 14"),
        toc_row("latihan-14", "Latihan Bab 14"),

        toc_row("bab-15", "BAB 15 Animasi Halus, Layar Responsif, &amp; Detektif Error (Debugging)", True),
        toc_row("sec-15-1", "15.1 Animasi Otomatis Tanpa Rumus Rumit Memakai AnimatedContainer &amp; Hero"),
        toc_row("sec-15-2", "15.2 Desain Luwes di Layar HP &amp; Tablet via MediaQuery &amp; LayoutBuilder"),
        toc_row("sec-15-3", "15.3 Memburu Bug UI dengan Widget Inspector &amp; Tabel Error Pemula"),
        toc_row("ringkasan-15", "Ringkasan Bab 15"),
        toc_row("latihan-15", "Latihan Bab 15"),

        toc_row("bab-16", "BAB 16 Proyek Akhir: Aplikasi Catatan Belajar (CatatKu) &amp; Rilis .apk", True),
        toc_row("sec-16-1", "16.1 Merancang Wireframe, Alur Layar, &amp; Struktur Folder Proyek"),
        toc_row("sec-16-2", "16.2 Membuat Model Data &amp; Halaman Utama CatatKuApp"),
        toc_row("sec-16-3", "16.3 Menambah Layar Form Catatan &amp; Pengujian Lengkap"),
        toc_row("sec-16-4", "16.4 Mengompilasi File Installer .apk untuk Ponsel Android Asli"),
        toc_row("ringkasan-16", "Ringkasan Bab 16"),
        toc_row("latihan-16", "Latihan Bab 16"),

        toc_row("penutup", "KATA PENUTUP PENULIS", True),
        toc_row("lampiran-a", "LAMPIRAN A: REFERENSI CEPAT WIDGET INTI FLUTTER", True),
        toc_row("lampiran-b", "LAMPIRAN B: PEMECAHAN MASALAH &amp; ERROR UMUM PEMULA", True),
        toc_row("lampiran-c", "LAMPIRAN C: CHEAT SHEET TERMINAL &amp; SHORTCUT VS CODE", True),
        toc_row("glosarium", "GLOSARIUM A–Z &amp; INDEKS TOPIK CEPAT", True),
    ])

    front = f"""
<!-- PAGE 1: COVER -->
<div class="cover-page">
  <img src="../assets/original/cover_flutter.jpg" alt="Cover Buku Flutter Fundamental Untuk Pemula">
</div>

<!-- PAGE 2: TITLE & CREDITS -->
<div class="title-page">
  <div>
    <div class="book-title">FLUTTER FUNDAMENTAL UNTUK PEMULA</div>
    <div class="book-subtitle">Panduan Langkah Demi Langkah Membangun Aplikasi Mobile Modern dari Nol Mutlak</div>
  </div>
  <div class="edition-block">
    EDISI TERBARU 2026<br>
    Disusun untuk Pemula Tanpa Pengalaman Pemrograman
  </div>
  <div class="credits-block">
    <b>Penulis:</b> Alfiansyah<br>
    <b>Komunitas:</b> PERMATA (Persatuan Mahasiswa Teknik Informatika)<br>
    <b>Cakupan:</b> Dasar Dart dari Nol, Setup VS Code, Widget &amp; Layout, State, REST API, hingga Build APK
  </div>
</div>

<!-- PAGE 3: HAK CIPTA -->
<div class="page-break" id="hak-cipta">
  <h1 class="section-heading-center">KETENTUAN HAK CIPTA</h1>
  <p>Sanksi Pelanggaran Undang-Undang Republik Indonesia Nomor 28 Tahun 2014 tentang Hak Cipta Pasal 113:</p>
  <ol>
    <li>Setiap Orang yang dengan tanpa hak melakukan pelanggaran hak ekonomi sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf i untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 1 (satu) tahun dan/atau pidana denda paling banyak Rp100.000.000,00 (seratus juta rupiah).</li>
    <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf c, huruf d, huruf f, dan/atau huruf h untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 3 (tiga) tahun dan/atau pidana denda paling banyak Rp500.000.000,00 (lima ratus juta rupiah).</li>
    <li>Setiap Orang yang dengan tanpa hak dan/atau tanpa izin Pencipta atau pemegang Hak Cipta melakukan pelanggaran hak ekonomi Pencipta sebagaimana dimaksud dalam Pasal 9 ayat (1) huruf a, huruf b, huruf e, dan/atau huruf g untuk Penggunaan Secara Komersial dipidana dengan pidana penjara paling lama 4 (empat) tahun dan/atau pidana denda paling banyak Rp1.000.000.000,00 (satu miliar rupiah).</li>
  </ol>
</div>

<!-- PAGE 4: KATA PENGANTAR -->
<div class="page-break" id="kata-pengantar">
  <h1 class="section-heading-center">KATA PENGANTAR</h1>
  <p>Puji syukur ke hadirat Tuhan Yang Maha Esa atas tersusunnya buku ajar <b>Flutter Fundamental Untuk Pemula</b> ini sebagai bagian dari seri belajar pemrograman komunitas <b>PERMATA (Persatuan Mahasiswa Teknik Informatika)</b>.</p>
  <p>Berbeda dari buku teknis lain yang langsung mengandaikan pembacanya sudah mahir mengoding sebelumnya, buku ini dirancang khusus untuk pelajar, mahasiswa baru, maupun pemula yang <b>belum pernah mengenal dunia pemrograman sama sekali</b>. Setiap konsep diperkenalkan bertahap memakai bahasa sehari-hari, gambar analogi visual yang bersih dan mudah ditangkap, serta kode berwarna yang langsung sesuai dengan tampilan asli antarmuka Flutter.</p>
  <p>Kita akan memulai perjalanan dari memahami cara kerja komputer dan bahasa Dart dari nol mutlak, memasang alat kerja di Windows maupun Linux, merakit balok penyusun layar bernama <i>Widget</i>, mengatur tata letak yang tidak terpotong di layar HP kecil maupun besar, membaca data internet, hingga menghasilkan berkas <code>.apk</code> yang bisa langsung dipasang di ponselmu sendiri.</p>
  <p>Terima kasih kepada seluruh pengurus PERMATA dan rekan-rekan mentor yang turut meninjau buku ini. Jangan ragu mengetik ulang setiap contoh kode dan berani mencoba—setiap programmer hebat pun selalu memulai dari baris kode pertamanya.</p>
  <p style="text-align:right;margin-top:16pt;"><b>Pamekasan, 2026<br>Alfiansyah &amp; Tim Penulis PERMATA</b></p>
</div>

<!-- PAGE 5+: DAFTAR ISI -->
<div class="page-break" id="daftar-isi">
  <h1 class="section-heading-center" style="margin-bottom:2pt;">DAFTAR ISI</h1>
  <div style="font-family:'Noto Sans',sans-serif;font-weight:700;font-size:9pt;color:#0f4c6c;margin-bottom:6pt;">Contents</div>
  <div class="toc-list">
    {toc_entries}
  </div>
</div>
"""

    parts = [front]

    # ==================== BAB 1 ====================
    parts.append(chapter_open(
        1,
        "Mengenal Dunia Aplikasi Mobile &amp; Keajaiban Flutter",
        [
            "Pernahkah terlintas di benakmu bagaimana aplikasi kasir, pemesan makanan, atau catatan kuliah di layar ponselmu bisa menampilkan tombol bulat, daftar foto yang bisa digulir mulus, dan berpindah halaman hanya dengan satu sentuhan jari?",
            "Di bab pembuka ini kita belum langsung mengutak-atik kode rumit; kamu cukup duduk santai membangun peta pemahaman dari nol mengenai dunia pembuatan aplikasi ponsel dan alasan mengapa <b>Flutter</b> menjadi senjata pilihan para pembuat aplikasi modern."
        ]
    ))

    parts.append(sec("sec-1-1", "1.1 Mengapa Aplikasi HP Dibangun Berbeda &amp; Apa Itu Flutter?"))
    parts.append(def_alinea([
        "Dahulu, jika sebuah tim ingin merilis satu aplikasi untuk dua jenis ponsel populer—Android (seperti Samsung atau Xiaomi) dan iPhone (iOS buatan Apple)—mereka terpaksa menulis dua proyek terpisah menggunakan dua bahasa pemrograman berbeda sehingga biaya serta waktunya membengkak dua kali lipat. Untuk mematahkan kerumitan itu, Google menghadirkan Flutter sebagai seperangkat perkakas pembuat antarmuka aplikasi (<i>UI toolkit</i>) yang memungkinkan kamu menulis satu basis kode tunggal lalu menerjemahkannya menjadi aplikasi cepat di Android, iOS, web, hingga desktop sekaligus.",
        "Ibarat seorang pelukis digital yang membawa kanvas beserta kuasnya sendiri ke mana pun ia pergi, Flutter menggambar langsung setiap piksel tombol, teks, dan animasi di layar ponsel berkecepatan sangat mulus tanpa bergantung pada komponen bawaan sistem operasi yang kerap berbeda bentuk antar-merek HP."
    ]))
    parts.append(illus_fig("bab1_mental_model.jpg", "Gambar: Analogi Flutter sebagai penyusun balok Lego antarmuka (Widget Tree) yang digambar langsung ke layar oleh mesin grafis cepat."))
    parts.append(table_box(
        ["Pembanding", "Cara Lama (2 Tim Terpisah)", "Cara Flutter (Satu Basis Kode)"],
        [
            ["<b>Bahasa &amp; Proyek</b>", "Kotlin untuk Android + Swift untuk iPhone secara terpisah.", "Cukup satu bahasa (<b>Dart</b>) untuk semua perangkat."],
            ["<b>Konsistensi Tampilan</b>", "Sering berbeda bentuk antar-versi HP Android lama &amp; baru.", "<b>100% identik</b> persis piksel demi piksel di semua ponsel."],
            ["<b>Kecepatan Belajar Pemula</b>", "Harus menguasai dua ekosistem dan dua gaya kode berbeda.", "Fokus menguasai satu konsep <b>Widget</b> untuk semua layar."],
        ],
        ["24%", "38%", "38%"]
    ))

    parts.append(sec("sec-1-2", "1.2 Kamus Istilah Dasar Aplikasi Mobile untuk Pemula Nol"))
    parts.append(def_alinea([
        "Membaca buku pemrograman di hari pertama sering terasa membingungkan bukan karena materinya sulit, melainkan karena banyaknya kata Inggris berulang seperti <i>SDK</i>, <i>Compile</i>, atau <i>Emulator</i>. Sebelum melangkah lebih jauh, mari simpan makna enam kata paling dasar tersebut dalam bahasa sehari-hari supaya perjalananmu terasa ringan sejak halaman pertama.",
    ]))
    parts.append(table_box(
        ["Istilah Asing", "Arti Sederhana untuk Pemula Non-IT"],
        [
            ["<b>Kode Sumber (Source Code)</b>", "Naskah instruksi berbahasa manusia yang kita ketik di editor agar dimengerti komputer."],
            ["<b>SDK (Software Development Kit)</b>", "Kotak perkakas lengkap dari Google berisi mesin penerjemah dan komponen siap pakai untuk merakit Flutter."],
            ["<b>Compile (Kompilasi)</b>", "Proses menerjemahkan kode ketikan kita menjadi aplikasi jadi (seperti berkas <code>.apk</code>) siap pasang di HP."],
            ["<b>Widget</b>", "Segala balok penyusun tampilan layar Flutter—mulai dari tulisan, tombol, foto, hingga bingkai jarak."],
            ["<b>Terminal / Command Prompt</b>", "Jendela perintah teks di komputer tempat kita mengetik instruksi ringkas seperti <code>flutter create</code>."],
            ["<b>Emulator</b>", "Aplikasi ponsel Android tiruan yang muncul di layar laptop supaya kita bisa mengetes karya meski tidak mencolok HP."],
        ],
        ["30%", "70%"]
    ))

    parts.append(sec("sec-1-3", "1.3 Mengenal Bahasa Dart &amp; Cara Kerja Hot Reload vs Rilis Cepat"))
    parts.append(def_alinea([
        "Setiap bahan bangunan memerlukan alat perakitnya masing-masing; di dunia web browser membaca HTML dan CSS, sedangkan di dalam Flutter kita berkomunikasi dengan mesin menggunakan bahasa pemrograman ramah pemula bernama Dart. Google merancang Dart agar punya dua mode kerja pintar yang saling melengkapi sepanjang proses belajar maupun saat aplikasi siap diedarkan.",
        "Ketika kamu masih merancang tampilan di laptop, Dart menyalakan mode cepat <i>Just-In-Time (JIT)</i> yang menghidupkan fitur andalan <i>Hot Reload</i>—cukup mengubah teks warna biru lalu menyimpan file, perubahan muncul di layar HP dalam sekejap mata tanpa menutup aplikasi. Begitu aplikasi selesai dan siap dibagikan ke teman atau Google Play Store, Dart beralih ke mode <i>Ahead-Of-Time (AOT)</i> untuk membungkus seluruh kode menjadi aplikasi ringan secepat aplikasi bawaan pabrik ponsel."
    ]))

    parts.append(sec("sec-1-4", "1.4 Mengenal Arsitektur Flutter (Framework, Engine, &amp; Embedder)"))
    parts.append(def_alinea([
        "Meskipun kita nanti cukup menulis kode di lapisan paling atas, mengenal secara garis besar bagaimana tiga lapisan tubuh Flutter saling berbicara akan menolongmu paham sumber masalah jika kelak bertemu kendala teknis.",
    ]))
    parts.append(orig_fig("flutter_architecture_diagram.png", "Gambar: Tiga lapisan utama arsitektur Flutter dari lapisan kode Dart atas hingga perender layar perangkat keras.", max_h="58mm"))
    parts.append(callout("tip", "Jangan Hafalkan Istilah Berat di Bab 1!", "Kamu cukup mengingat gambaran besarnya: kode Dart yang kita tulis berada di lapisan paling atas (<i>Framework</i>), sementara tugas berat melukis ke layar (<i>Engine Impeller</i>) dan meminjam fitur tombol/layar HP (<i>Embedder</i>) otomatis dikerjakan oleh Flutter di belakang layar."))

    parts.append(ringkasan_bab(1, [
        "<b>Flutter</b> memampukan kita membuat satu proyek untuk berjalan mulus di Android, iOS, web, dan desktop sekaligus.",
        "Seluruh tampilan aplikasi Flutter dirangkai menggunakan balok penyusun bernama <b>Widget</b> dan ditulis dalam bahasa <b>Dart</b>.",
        "Mode pengembangan mengandalkan <b>Hot Reload</b> super cepat, sementara mode produksi dikompilasi penuh menjadi aplikasi native yang kencang."
    ]))
    parts.append(latihan_bab(1, [
        "Jelaskan dengan kata-katamu sendiri keuntungan memakai satu basis kode Flutter dibanding membangun aplikasi Android dan iPhone secara terpisah!",
        "Apa perbedaan sederhana antara <i>Emulator</i> dan file aplikasi jadi <code>.apk</code>?"
    ], "Tuliskan pada buku catatanmu ide satu aplikasi sederhana yang kelak paling ingin kamu wujudkan setelah menamatkan buku ini (misalnya daftar belanja, catatan jadwal kuliah, atau katalog menu)."))
    parts.append(chapter_close())

    # ==================== BAB 2 ====================
    parts.append(chapter_open(
        2,
        "Belajar Dasar Pemrograman Dart dari Nol Mutlak",
        [
            "Jika kamu belum pernah menulis satu baris pun kode pemrograman seumur hidupmu, bab ini memang sengaja ditulis khusus untukmu! Sebelum menyentuh tampilan layar Flutter yang berwarna-warni, kita perlu menguasai tata bahasa dasarnya yaitu <b>Dart</b> secara santai agar setiap kode Widget di bab berikutnya langsung masuk akal dan tidak terasa seperti mantra sihir."
        ]
    ))

    parts.append(sec("sec-2-1", "2.1 Program Pertama: Memahami main() dan Perintah print()"))
    parts.append(def_alinea([
        "Komputer pada dasarnya sangat patuh namun tidak bisa menebak niat kita; ia selalu mencari satu pintu masuk resmi bernama fungsi <code>main()</code> untuk mulai membaca instruksi dari atas ke bawah. Di dalam kurung kurawal fungsi inilah kita menuliskan perintah dasar seperti <code>print(...)</code> guna mencetak tulisan ke layar terminal, di mana setiap kalimat perintah wajib ditutup tanda titik koma <code>;</code> sebagai tanda akhir kalimat.",
    ]))
    parts.append(code_box(
        "Dart: Menyapa komputer melalui fungsi main() dan print()",
        '// Teks setelah tanda "//" adalah catatan pengingat bagi manusia (diabaikan komputer)\nvoid main() {\n  print("Halo! Ini kode Dart pertamaku.");\n  print("Hari ini saya siap belajar Flutter.");\n}',
        "Untuk mencoba cepat tanpa menginstal apa pun terlebih dahulu, kamu dapat membuka situs resmi <code>dartpad.dev</code> lewat browser, tempel kode di atas, lalu tekan tombol <b>Run</b>."
    ))
    parts.append(table_box(
        ["Istilah pada Kode", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Fungsi Masuk (Entry Point)</b>", "Pintu gerbang pertama yang selalu dicari komputer saat menjalankan program.", "<code>void main() { ... }</code> — semua instruksi diletakkan di antara kurung <code>{</code> dan <code>}</code>."],
            ["<b>Kata Kunci <code>void</code></b>", "Penanda bahwa fungsi ini cukup bekerja menjalankan perintah tanpa mengirim nilai balikan.", "Kata <code>void</code> tepat di sebelah kiri tulisan <code>main()</code>."],
            ["<b>Perintah Cetak</b>", "Alat untuk menampilkan kalimat ke jendela terminal/konsol.", "<code>print(\"Halo!...\");</code> — teks yang dicetak wajib diapit tanda kutip."],
            ["<b>Titik Koma (<code>;</code>)</b>", "Tanda berhenti di akhir kalimat instruksi (mirip tanda titik pada kalimat Indonesia).", "Simbol <code>;</code> di paling belakang setiap baris <code>print(...);</code>."],
            ["<b>Komentar (<code>//</code>)</b>", "Catatan pengingat khusus manusia yang tidak akan dieksekusi oleh komputer.", "Baris <code>// Teks setelah tanda...</code> di baris paling atas."],
        ],
        ["24%", "36%", "40%"]
    ))

    parts.append(sec("sec-2-2", "2.2 Variabel (Kotak Data) &amp; Tipe Data Dasar (String, int, bool)"))
    parts.append(def_alinea([
        "Bayangkan sedang mengemas barang pindahan rumah ke dalam kardus lalu menempelkan stiker nama di depannya agar tidak lupa isinya saat dibutuhkan lagi. Di dalam pemrograman, kotak penyimpanan data berlabel itulah yang disebut variabel—kamu cukup menuliskan jenis barangnya, memberi nama label unik, mengisi nilainya, lalu memanggil nama kotak tersebut kapan pun dibutuhkan.",
        "Empat jenis isi kotak paling sering kita temui di Dart sangat mudah diingat: <code>String</code> untuk tulisan teks di dalam tanda kutip, <code>int</code> untuk bilangan bulat utuh, <code>double</code> untuk angka pecahan berkoma titik, dan <code>bool</code> untuk status sakelar sederhana yang cuma bernilai benar (<code>true</code>) atau salah (<code>false</code>). Bila nilai kotak tidak pernah berubah selama program hidup, tambahkan kata kunci <code>final</code> atau <code>const</code> agar lebih aman serta hemat memori."
    ]))
    parts.append(illus_fig("ai_dart_variabel_fungsi.png", "Gambar: Analogi variabel sebagai kotak penyimpan data berlabel dan fungsi sebagai mesin pengolah input menjadi keluaran.", max_h="64mm"))
    parts.append(code_box(
        "Dart: Membuat variabel berbagai tipe dan menampilkannya",
        'void main() {\n  String namaSiswa = "Rina Putri"; // Teks wajib di dalam tanda kutip\n  int umur = 19;                   // Bilangan bulat tanpa titik\n  double ipk = 3.85;               // Pecahan memakai titik, bukan koma\n  bool statusAktif = true;         // Hanya true atau false\n\n  // Menyelipkan nilai variabel ke dalam kalimat pakai tanda "$"\n  print("Nama: $namaSiswa, Umur: $umur tahun");\n  print("IPK: $ipk | Aktif: $statusAktif");\n}',
        "Keluaran di layar konsol: <code>Nama: Rina Putri, Umur: 19 tahun</code> lalu <code>IPK: 3.85 | Aktif: true</code>."
    ))
    parts.append(table_box(
        ["Istilah Konsep", "Artinya Apa?", "Kodingannya yang Mana? (Rumus: Tipe + Nama = Nilai;)"],
        [
            ["<b>Tipe Data</b>", "Aturan jenis isi kotak supaya komputer tahu apakah isinya huruf, angka bulat, desimal, atau status.", "Kata paling kiri: <code>String</code> (teks), <code>int</code> (angka bulat), <code>double</code> (angka koma titik), <code>bool</code> (benar/salah)."],
            ["<b>Variabel</b>", "Nama label kardus tempat menampung datanya agar mudah dipanggil kembali.", "Nama setelah tipe data: <code>namaSiswa</code>, <code>umur</code>, <code>ipk</code>, dan <code>statusAktif</code>."],
            ["<b>Operator Isi (<code>=</code>) &amp; Nilai</b>", "Tanda <code>=</code> berarti memasukkan nilai sebelah kanan ke dalam kotak sebelah kiri.", "<code>= \"Rina Putri\"</code> atau <code>= 19</code>."],
            ["<b>String Interpolation</b>", "Cara menyisipkan isi kotak variabel langsung ke tengah kalimat teks tanpa memutus tanda kutip.", "Tanda dolar <code>$namaSiswa</code> dan <code>$umur</code> di dalam <code>print(\"Nama: $namaSiswa...\")</code>."],
        ],
        ["22%", "36%", "42%"]
    ))

    parts.append(sec("sec-2-3", "2.3 Logika Keputusan (if / else) &amp; Perulangan (for)"))
    parts.append(def_alinea([
        "Aplikasi pintar tidak sekadar mencetak kalimat kaku dari atas ke bawah, melainkan mampu memilih langkah berbeda sesuai situasi—persis seperti kamu membawa payung apabila melihat langit mendung. Pengambilan keputusan bercabang di Dart memakai kata kunci <code>if</code> untuk memeriksa syarat di dalam kurung serta <code>else</code> sebagai jalur alternatif ketika syarat tidak terpenuhi.",
        "Selain memilih cabang, sering kali program perlu mengulang tugas yang sama puluhan kali—seperti mencetak 5 kartu nama antrean sekaligus—tanpa harus menyalin baris perintah berkali-kali. Untuk tugas berulang yang terukur jumlah putarannya, kita memakai blok perulangan <code>for</code> yang menghitung otomatis dari angka awal hingga batas akhir."
    ]))
    parts.append(illus_fig("ai_logika_alur.png", "Gambar: Ilustrasi visual alur percabangan syarat (if/else) dan siklus perulangan otomatis (for loop).", max_h="62mm"))
    parts.append(code_box(
        "Dart: Memilih keputusan dengan if/else dan mengulang dengan for",
        'void main() {\n  int nilaiUjian = 82;\n\n  if (nilaiUjian >= 75) {\n    print("Selamat, kamu LULUS ujian!");\n  } else {\n    print("Tetap semangat, mari latihan lagi.");\n  }\n\n  // Mengulang cetak angka 1 sampai 3 secara otomatis\n  for (int nomor = 1; nomor <= 3; nomor++) {\n    print("Kartu antrean ke-$nomor");\n  }\n}',
        "Tanda <code>>=</code> artinya lebih besar atau sama dengan, sedangkan <code>nomor++</code> menambah nilai angka sebanyak 1 setiap putaran selesai."
    ))
    parts.append(table_box(
        ["Istilah Logika", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Syarat Kondisi (<code>if</code>)</b>", "Pemeriksa kebenaran pertanyaan Ya/Tidak sebelum menjalankan baris perintah.", "<code>if (nilaiUjian &gt;= 75) { ... }</code> — syaratnya berada di dalam kurung biasa <code>(...)</code>."],
            ["<b>Jalur Cadangan (<code>else</code>)</b>", "Blok perintah yang otomatis berjalan hanya jika syarat <code>if</code> bernilai salah.", "<code>else { print(\"Tetap semangat...\"); }</code>."],
            ["<b>Perulangan (<code>for Loop</code>)</b>", "Mesin pengulang tugas dari angka awal hingga batas syarat berhenti.", "<code>for (int nomor = 1; nomor &lt;= 3; nomor++)</code> (mulai <code>1</code>; ulang selagi <code>&lt;= 3</code>; tambah <code>+1</code> tiap selesai)."],
        ],
        ["22%", "36%", "42%"]
    ))

    parts.append(sec("sec-2-4", "2.4 Mengolah Daftar Data (List, Map) &amp; Membuat Fungsi"))
    parts.append(def_alinea([
        "Kalau variabel tunggal tadi hanya muat satu barang per kardus, bagaimana kalau kita perlu menyimpan sepuluh nama menu makanan sekaligus? Dart menyediakan wadah daftar berurut bernomor indeks mulai dari nol bernama <code>List</code> (ditulis dalam kurung siku <code>[...]</code>) dan wadah pasangan label-isi bagai kamus bernama <code>Map</code> (ditulis dalam kurung kurawal <code>{...}</code>).",
        "Agar baris instruksi yang sering terpakai—semisal rumus menghitung total belanja—tidak diketik berulang-ulang di banyak tempat, kita merakitnya menjadi satu mesin mini bernama fungsi (<i>function</i>) yang siap menerima bahan masukan (<i>parameter</i>) lalu mengembalikan hasil olahannya lewat kata kunci <code>return</code>."
    ]))
    parts.append(code_box(
        "Dart: Menggabungkan List, Map, dan fungsi penjumlahan sederhana",
        '// Membuat mesin fungsi bernama hitungTotal\nint hitungTotal(int harga, int jumlah) {\n  return harga * jumlah;\n}\n\nvoid main() {\n  List<String> menu = ["Nasi Goreng", "Es Teh", "Soto"];\n  print("Menu pertama (indeks 0): ${menu[0]}");\n\n  Map<String, dynamic> siswa = {\n    "nama": "Budi",\n    "nilai": 90,\n  };\n  print("Siswa: ${siswa["nama"]}");\n\n  int bayar = hitungTotal(15000, 2);\n  print("Total bayar: Rp$bayar");\n}',
        "Ingat aturan emas komputer: nomor urut di dalam <code>List</code> selalu dihitung mulai dari angka <b>0</b>, bukan 1!"
    ))
    parts.append(table_box(
        ["Istilah Data &amp; Fungsi", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>List (Daftar Berurut)</b>", "Wadah satu baris yang menampung banyak data sesuai nomor urut indeks mulai 0.", "<code>List&lt;String&gt; menu = [\"Nasi Goreng\", ...];</code> (cirinya kurung siku <code>[...]</code>) dan dipanggil memakai <code>menu[0]</code>."],
            ["<b>Map (Kamus Kunci-Isi)</b>", "Wadah penyimpan banyak informasi memakai label kata kunci yang jelas.", "<code>Map&lt;String, dynamic&gt; siswa = {\"nama\": \"Budi\", ...};</code> (cirinya kurung kurawal <code>{...}</code> berpasangan <code>kunci: isi</code>)."],
            ["<b>Parameter &amp; Return</b>", "<i>Parameter</i> adalah bahan masukan fungsi; <i>return</i> mengembalikan hasil olahannya.", "<code>int hitungTotal(int harga, int jumlah)</code> (parameter di dalam <code>()</code>) lalu baris <code>return harga * jumlah;</code>."],
            ["<b>Memanggil Fungsi</b>", "Memerintah fungsi bekerja sambil mengirim angka nyata (<i>argumen</i>).", "<code>hitungTotal(15000, 2)</code> — angka <code>15000</code> masuk ke <code>harga</code> dan <code>2</code> masuk ke <code>jumlah</code>."],
        ],
        ["22%", "36%", "42%"]
    ))

    parts.append(sec("sec-2-5", "2.5 Mengenal Class (Cetakan Kue), Objek, &amp; Null Safety (? / ??)"))
    parts.append(def_alinea([
        "Bayangkan seorang pembuat kue memiliki satu buah cetakan logam berbentuk bintang yang bisa dipakai mencetak puluhan kue manis dengan warna rasa berbeda-beda. Di dalam Dart dan Flutter, cetakan rancangan itulah yang dinamakan <code>class</code>, properti bahannya menjadi variabel di dalamnya, dan tiap kue nyata yang lahir dari cetakan tersebut disebut objek (<i>object</i>)—nanti hampir seluruh balok Widget Flutter berbentuk <code>class</code> seperti ini.",
        "Terakhir, agar aplikasi HP tidak mendadak mati sendiri (<i>crash</i>) hanya karena sebuah kolom formulir lupa diisi data alias kosong (<i>null</i>), Dart melindungi kodenya sejak awal dengan aturan <i>Null Safety</i>: variabel biasa dilarang keras bernilai kosong kecuali kita menambahkan tanda tanya <code>?</code> sebagai izin khusus boleh kosong dan operator cadangan <code>??</code> sebagai pengganti darurat ketika nilainya kebetulan masih kosong."
    ]))
    parts.append(code_box(
        "Dart: Cetakan class Peserta serta penggunaan aman Null Safety (? &amp; ??)",
        'class Peserta {\n  final String nama;\n  final String? hobi; // Tanda "?" berarti kolom hobi boleh kosong (null)\n\n  // Konstruktor: pintu masuk saat membuat kue/objek baru\n  Peserta({required this.nama, this.hobi});\n}\n\nvoid main() {\n  final rina = Peserta(nama: "Rina"); // hobi tidak diisi -> bernilai null\n  String infoHobi = rina.hobi ?? "Belum mengisi hobi";\n  print("${rina.nama} - $infoHobi");\n}',
        "Kata kunci <code>required</code> di depan <code>this.nama</code> mewajibkan pengisian nama agar tidak lupa, sementara <code>??</code> otomatis memakai teks cadangan saat <code>hobi</code> masih <code>null</code>."
    ))
    parts.append(table_box(
        ["Istilah OOP &amp; Keamanan", "Artinya Apa?", "Kodingannya yang Mana?"],
        [
            ["<b>Class (Cetakan)</b>", "Denah atau cetakan biru yang merangkum data dan perilaku satu entitas.", "<code>class Peserta { ... }</code> (nama class selalu diawali huruf kapital!)."],
            ["<b>Properti (Field)</b>", "Variabel ciri khas yang menempel di dalam class.", "<code>final String nama;</code> dan <code>final String? hobi;</code>."],
            ["<b>Constructor &amp; required</b>", "Fungsi penyambut bernama persis sama dengan class untuk mengisikan nilai awal.", "<code>Peserta({required this.nama, this.hobi});</code> — <code>required</code> artinya wajib diisi saat dipanggil."],
            ["<b>Object (Hasil Cetakan)</b>", "Wujud nyata yang diciptakan dari class dan disimpan dalam variabel.", "<code>final rina = Peserta(nama: \"Rina\");</code>."],
            ["<b>Null Safety (<code>?</code> &amp; <code>??</code>)</b>", "Izin kolom boleh kosong (<code>?</code>) dan nilai pengganti darurat jika benar-benar kosong (<code>??</code>).", "<code>String? hobi;</code> serta baris cadangan <code>rina.hobi ?? \"Belum mengisi hobi\"</code>."],
        ],
        ["23%", "36%", "41%"]
    ))
    parts.append(callout("best", "Sekilas tentang async &amp; await (Menunggu Pesanan)", "Nanti di Bab 14 saat mengambil data dari internet, kita akan bertemu kata <code>Future</code>, <code>async</code>, dan <code>await</code>. Bayangkan saja seperti memesan kopi di kasir: sembari kopi diracik (proses butuh waktu), kamu menunggu hasilnya dengan <code>await</code> tanpa membekukan layar HP pengguna!"))

    parts.append(ringkasan_bab(2, [
        "Eksekusi program Dart selalu dimulai dari fungsi <code>void main()</code> dan diakhiri titik koma <code>;</code> pada tiap perintah.",
        "Variabel menyimpan data sesuai tipe (<code>String</code>, <code>int</code>, <code>double</code>, <code>bool</code>, <code>List</code>, <code>Map</code>), sementara <code>if/else</code> dan <code>for</code> mengatur keputusan dan pengulangan.",
        "<code>class</code> adalah cetakan untuk membentuk objek Widget, dan fitur <i>Null Safety</i> (<code>?</code> serta <code>??</code>) menjaga aplikasi bebas error saat data kosong."
    ]))
    parts.append(latihan_bab(2, [
        "Mengapa penulisan pecahan angka tiga setengah dalam kode Dart ditulis <code>3.5</code> dan bukan <code>3,5</code>?",
        "Pada daftar <code>List&lt;String&gt; buah = [\"Apel\", \"Jeruk\", \"Mangga\"];</code>, nilai indeks ke berapa yang mengambil kata <code>\"Jeruk\"</code>?"
    ], "Buka <code>dartpad.dev</code> lewat browser laptopmu, tulis ulang contoh <code>class Peserta</code> di atas lalu ciptakan dua objek temanmu (satu mengisi <code>hobi</code> dan satu membiarkannya kosong) serta cetak hasilnya!"))
    parts.append(chapter_close())

    # ==================== BAB 3 ====================
    parts.append(chapter_open(
        3,
        "Persiapan Laptop &amp; Instalasi Flutter Step-by-Step",
        [
            "Sekarang dasar logika Dart sudah berada di genggamanmu, waktunya menyiapkan bengkel kerja di laptop pribadimu sendiri. Mari melangkah pelan dan tertib memasang seluruh perkakas resmi Flutter di Windows maupun Linux tanpa melewati satu pun langkah krusial."
        ]
    ))

    parts.append(sec("sec-3-1", "3.1 Memeriksa Spesifikasi Laptop (RAM, SSD, &amp; Virtualisasi)"))
    parts.append(def_alinea([
        "Merakit aplikasi Android di laptop membutuhkan beberapa program berjalan serentak di latar belakang—seperti editor kode, mesin kompilasi, dan ponsel tiruan di layar. Oleh karena itu, memastikan kapasitas memori serta ruang disk tersedia sejak awal mencegah laptop mendadak macet di tengah jalan saat proses instalasi memakan ruang beberapa gigabita.",
    ]))
    parts.append(table_box(
        ["Komponen", "Syarat Minimal Berjalan", "Rekomendasi Nyaman Belajar"],
        [
            ["<b>Prosesor</b>", "64-bit Intel Core i3 / AMD Ryzen 3", "Intel Core i5 / Ryzen 5 generasi modern (mendukung VT-x / AMD-V)"],
            ["<b>Memori (RAM)</b>", "8 GB (disarankan pakai HP fisik daripada emulator)", "16 GB agar VS Code + Emulator + Browser berjalan mulus bersamaan"],
            ["<b>Penyimpanan</b>", "SSD dengan sisa kosong minimal 15 GB", "SSD NVMe dengan ruang kosong minimal 25–30 GB"],
            ["<b>Sistem Operasi</b>", "Windows 10/11 64-bit atau Ubuntu 22.04 LTS+", "Keduanya sama kuat dan didukung resmi oleh Google"],
        ],
        ["22%", "36%", "42%"]
    ))

    parts.append(sec("sec-3-2", "3.2 Instalasi di Windows: Git, Ekstrak C:\\src\\flutter, &amp; PATH"))
    parts.append(def_alinea([
        "Pada sistem operasi Windows, dua rintangan paling sering dialami pemula adalah salah menaruh folder instalasi ke lokasi berspasi dan lupa memperkenalkan perintah terminal ke sistem. Peringatan paling penting: jangan pernah menaruh folder Flutter ke dalam <code>C:\\Program Files\\</code> karena mengandung spasi dan penguncian hak administrator; buatlah folder bersih tanpa spasi seperti <code>C:\\src\\flutter</code>.",
        "Selain lokasi folder, kita juga perlu mendaftarkan alamat folder <code>C:\\src\\flutter\\bin</code> ke dalam Environment Variable <i>PATH</i> Windows supaya terminal PowerShell maupun Command Prompt di folder mana pun langsung mengenali perintah <code>flutter</code>."
    ]))
    parts.append(illus_fig("bab0_setup_flow.jpg", "Gambar: Peta alur persiapan dan instalasi Flutter SDK baik di lingkungan Linux maupun Windows.", max_h="58mm"))
    parts.append("""<ol>
      <li><b>Langkah 1 &mdash; Buka Situs Resmi Flutter di Browser:</b> Buka Google Chrome dan kunjungi <code>https://docs.flutter.dev/<wbr>install</code>. Pilih tombol biru <b>Install with VS Code</b> (panah 1 untuk instalasi otomatis lewat ekstensi VS Code) atau tombol <b>Download SDK and install</b> (panah 2 jika ingin mengunduh berkas <code>.zip</code> manual lalu pilih <b>Windows</b>).</li>
      <li><b>Langkah 2 &mdash; Pasang Git &amp; Aktifkan Developer Mode:</b> Unduh Git for Windows dari <code>https://git-scm.com/downloads</code> dan instal hingga selesai. Lalu tekan tombol Windows, buka <i>Settings &rarr; Privacy &amp; security &rarr; For developers</i>, dan geser aktifkan <b>Developer Mode</b>.</li>
      <li><b>Langkah 3 &mdash; Ekstrak ZIP ke <code>C:\\src\\flutter</code>:</b> Buat folder baru di drive <code>C:\\src</code>, lalu ekstrak seluruh isi arsip ZIP Flutter SDK ke dalamnya sehingga file <code>flutter.bat</code> berada persis di jalur <code>C:\\src\\flutter\\bin</code> (panah 1 pada gambar di bawah).</li>
      <li><b>Langkah 4 &mdash; Daftarkan Environment Variable PATH:</b> Tekan tombol Windows, ketik <code>env</code>, pilih <i>Edit the system environment variables</i> &rarr; klik tombol <b>Environment Variables...</b> &rarr; pada daftar <i>User variables</i> klik baris <b>Path</b> lalu klik <b>Edit...</b> &rarr; klik tombol <b>New</b> (panah 2), ketik persis <code>C:\\src\\flutter\\bin</code> (panah 3), lalu klik <b>OK</b> (panah 4) untuk menyimpan.</li>
      <li><b>Langkah 5 &mdash; Pasang Android Studio &amp; Command-line Tools:</b> Buka Chrome ke alamat <code>https://developer.android.com/<wbr>studio</code>, klik tombol putih <b>Download Android Studio</b> (panah 1) lalu pasang hingga tuntas. Setelah selesai, buka Android Studio &rarr; klik menu <b>More Actions &rarr; SDK Manager</b> &rarr; buka tab <b>SDK Tools</b> (panah 1), beri centang kotak <b>Android SDK Command-line Tools (latest)</b> (panah 2), lalu klik <b>Apply</b> (panah 3) dan <b>OK</b> agar Flutter bisa berkomunikasi dengan SDK Android.</li>
    </ol>""")
    parts.append(orig_fig("ss_setup_01_flutter_web.png", "Screenshot Browser: Halaman resmi docs.flutter.dev/install dengan pilihan Install with VS Code (1) atau Download SDK manual (2).", from_screenshots=True, max_h="58mm"))
    parts.append(orig_fig("ss_setup_02_win_path.png", "Screenshot Windows: Ekstrak folder SDK ke C:\\src\\flutter\\bin (1), lalu tekan New (2), isi C:\\src\\flutter\\bin (3), dan klik OK (4) di pengaturan PATH.", from_screenshots=True, max_h="56mm"))
    parts.append(orig_fig("ss_setup_03_android_studio.png", "Screenshot Browser: Halaman resmi developer.android.com/studio dengan tombol unduhan Android Studio (panah 1).", from_screenshots=True, max_h="56mm"))
    parts.append(orig_fig("ss_setup_03b_sdk_manager.png", "Screenshot Android Studio: Tab SDK Tools (1), centang Android SDK Command-line Tools (2), lalu tekan Apply (3).", from_screenshots=True, max_h="52mm"))

    parts.append(sec("sec-3-3", "3.3 Instalasi Flutter di Linux &amp; Akselerasi KVM Emulator"))
    parts.append(def_alinea([
        "Pengguna Linux (Ubuntu, Linux Mint, Debian, dan turunannya) biasanya menikmati proses kompilasi yang terasa lebih enteng karena terminal menjadi alat kerja utama sehari-hari. Setelah memasang dependensi sistem, kita cukup mengekstrak arsip <code>tar.xz</code> SDK ke direktori home pengguna lalu mendaftarkan lokasinya ke berkas konfigurasi shell <code>~/.bashrc</code>.",
    ]))
    parts.append(term_box(
        "Terminal Linux: Memasang dependensi dan mendaftarkan Flutter ke PATH",
        "# 1. Pasang paket alat dasar Linux & library desktop\nsudo apt update && sudo apt install -y curl git unzip xz-utils zip libglu1-mesa clang cmake ninja-build pkg-config libgtk-3-dev\n\n# 2. Ekstrak SDK ke folder ~/development (setelah diunduh)\nmkdir -p ~/development\ntar -xf flutter_linux_*.tar.xz -C ~/development/\n\n# 3. Daftarkan permanen ke PATH terminal (~/.bashrc)\necho 'export PATH=\"$HOME/development/flutter/bin:$PATH\"' >> ~/.bashrc\nsource ~/.bashrc",
        "Buka terminal baru setelah selesai, lalu pastikan perintah <code>flutter --version</code> tampil tanpa pesan <i>command not found</i>."
    ))

    parts.append(sec("sec-3-4", "3.4 Membaca Hasil Pemeriksaan Kesehatan via flutter doctor"))
    parts.append(def_alinea([
        "Daripada menebak-nebak apakah instalasimu sudah lengkap atau masih ada komponen yang tercecer, tim Flutter membekali kita dokter diagnosa pribadi bernama perintah <code>flutter doctor</code>. Cukup ketikkan satu kalimat perintah tersebut di terminal, maka sistem akan memeriksa kesehatan SDK, alat Android, Chrome web, hingga editor VS Code secara otomatis.",
    ]))
    parts.append(orig_fig("flutter_doctor_terminal.png", "Gambar: Contoh tampilan terminal flutter doctor -v saat seluruh perkakas hijau terpasang siap tempur.", max_h="64mm"))
    parts.append(callout("warn", "Cara Membaca Tanda &amp; Mengatasi Peringatan Lisensi Android", "Jangan panik jika melihat tanda seru kuning <code>[!] Android license status unknown</code> atau belum mencentang lisensi! Ketik saja <code>flutter doctor --android-licenses</code> di terminal lalu ketik huruf <code>y</code> dan Enter berulang kali untuk menyetujui seluruh perjanjian lisensi resmi."))

    parts.append(ringkasan_bab(3, [
        "Hindari menaruh folder instalasi Flutter di alamat berspasi seperti <code>C:\\Program Files\\</code>; pakailah jalur aman seperti <code>C:\\src\\flutter</code> atau <code>~/development/flutter</code>.",
        "Daftarkan folder <code>flutter/bin</code> ke <b>Environment PATH</b> agar perintah <code>flutter</code> dikenali dari folder mana saja.",
        "Gunakan <code>flutter doctor</code> untuk memeriksa kesehatan setup dan jalankan <code>flutter doctor --android-licenses</code> jika muncul peringatan lisensi."
    ]))
    parts.append(latihan_bab(3, [
        "Mengapa pengguna Windows dilarang keras mengekstrak berkas ZIP Flutter SDK ke dalam folder <code>C:\\Program Files\\</code>?",
        "Apa tujuan perintah <code>flutter doctor --android-licenses</code> ketika pertama kali selesai menginstal Android Studio?"
    ], "Buka terminal komputermu lalu jalankan perintah <code>flutter doctor</code>; pastikan tanda centang hijau sudah menyala pada komponen <b>Flutter</b>, <b>Android toolchain</b>, serta <b>VS Code</b>."))
    parts.append(chapter_close())

    # ==================== BAB 4 ====================
    parts.append(chapter_open(
        4,
        "Mengatur VS Code, Emulator, &amp; Menghubungkan HP Asli",
        [
            "Laptop yang sudah terpasang Flutter SDK masih perlu dihubungkan ke ruang ketik kode yang nyaman dan layar ponsel tempat aplikasi diuji. Di bab ini kita menyiapkan Visual Studio Code dengan fitur pemandu garis cerdas serta menghubungkan HP Android fisik maupun emulator di layar."
        ]
    ))

    parts.append(sec("sec-4-1", "4.1 Memasang Extension Wajib Flutter &amp; Dart di VS Code"))
    parts.append(def_alinea([
        "Walaupun kode Dart bisa diketik di editor teks apa pun, memakai Visual Studio Code (VS Code) tanpa ekstensi resmi ibarat bekerja dengan mata tertutup karena tidak ada koreksi otomatis atau tombol jalankan instan. Unduh VS Code dari situs resminya, kemudian pasang ekstensi resmi bernama Flutter agar pelengkap otomatis, pewarnaan Widget, serta pemilih layar HP langsung muncul siap pakai.",
    ]))
    parts.append("""<ol>
      <li><b>Langkah 1 &mdash; Unduh &amp; Pasang VS Code:</b> Buka Chrome menuju <code>https://code.visualstudio.com/<wbr>download</code>, lalu klik tombol <b>Download (x64 &middot; User Installer)</b> pada kartu <b>Windows</b> (panah 1). Saat menginstal, pastikan kotak <i>Add to PATH</i> dicentang sebelum menekan <i>Next</i> hingga <i>Install</i> selesai.</li>
      <li><b>Langkah 2 &mdash; Pasang Ekstensi Flutter di VS Code:</b> Buka aplikasi VS Code, klik ikon kotak-kotak <b>Extensions</b> di bilah kiri paling bawah atau tekan <code>Ctrl + Shift + X</code> (panah 1), ketik kata <b>Flutter</b> pada kolom pencarian paling atas (panah 2), lalu klik tombol biru <b>Install</b> milik <i>Dart-Code</i> (panah 3)&mdash;otomatis ekstensi pendamping <b>Dart</b> ikut terpasang serentak.</li>
    </ol>""")
    parts.append(orig_fig("ss_setup_04_vscode_dl.png", "Screenshot Browser: Halaman download Visual Studio Code di code.visualstudio.com dengan panah merah ke installer Windows (1).", from_screenshots=True, max_h="56mm"))
    parts.append(orig_fig("ss_setup_04b_vscode_ext.png", "Screenshot VS Code: Klik ikon Extensions (1), ketik Flutter pada kolom cari (2), lalu klik Install (3).", from_screenshots=True, max_h="54mm"))

    parts.append(sec("sec-4-2", "4.2 Mengaktifkan Garis Pemandu Widget (UI Guides) &amp; settings.json"))
    parts.append(def_alinea([
        "Kode Flutter memiliki susunan kurung bertingkat seperti anak tangga bersarang yang terkadang membuat mata pemula pusing mencari pasangan kurung tutupnya. Untuk menolong pandanganmu melacak susunan ayah-anak antar-widget dengan mudah, VS Code memiliki fitur canggih bernama <i>Flutter UI Guides</i> yang menggambar garis bantu pohon rapi tepat di samping kode.",
    ]))
    parts.append(orig_fig("vscode_flutter_guides.png", "Gambar: Garis bantu horizontal dan vertikal (Flutter UI Guides) di VS Code yang memperjelas batas kurung setiap Widget.", max_h="58mm"))
    parts.append(code_box(
        "JSON: Pengaturan nyaman VS Code (settings.json) untuk pemula Flutter",
        '{\n  // Memunculkan garis silsilah pohon antar-Widget di editor\n  "dart.previewFlutterUiGuides": true,\n  "dart.previewFlutterUiGuidesCustomTracking": true,\n  // Menampilkan label petunjuk di ujung kurung penutup ")"\n  "dart.closingLabels": true,\n  // Otomatis merapikan indentasi tiap menekan Ctrl+S\n  "editor.formatOnSave": true,\n  // Mewarnai pasangan kurung agar tidak pernah tertukar\n  "editor.bracketPairColorization.enabled": true\n}',
        "Tekan <code>Ctrl + Shift + P</code> di VS Code lalu ketik <code>Preferences: Open User Settings (JSON)</code> untuk menambahkan baris pengaturan di atas."
    ))

    parts.append(sec("sec-4-3", "4.3 Menghubungkan Ponsel Android Sendiri (USB Debugging)"))
    parts.append(def_alinea([
        "Apabila laptopmu memiliki RAM 8 GB, menjalankan emulator virtual bersamaan dengan VS Code bisa membuat komputer terasa berat dan lambat. Solusi paling enteng dan menyenangkan adalah mencolokkan HP Android aslimu sendiri lewat kabel data USB agar aplikasi langsung meluncur nyata di genggaman tanganmu melalui fitur <i>USB Debugging</i>.",
    ]))
    parts.append("""<ol>
      <li><b>Aktifkan Mode Pengembang (Developer Options):</b> Buka menu <i>Pengaturan / Settings &rarr; Tentang Ponsel (About Phone)</i> di HP Androidmu, lalu ketuk baris tulisan <b>Nomor Bentukan (Build Number)</b> sebanyak <b>7 kali berturut-turut</b> (panah 1) hingga muncul pesan singkat <i>"Anda kini menjadi developer"</i>.</li>
      <li><b>Nyalakan USB Debugging:</b> Masuk kembali ke <i>Sistem &rarr; Opsi Pengembang (Developer Options)</i> lalu geser sakelar <b>USB Debugging</b> hingga berwarna biru aktif (panah 2).</li>
      <li><b>Colokkan Kabel &amp; Beri Izin:</b> Sambungkan HP ke laptop via kabel data USB yang bagus (bukan kabel charger putus data), pilih mode <i>Transfer File (MTP)</i>, lalu centang <i>Selalu izinkan dari komputer ini</i> dan ketuk <b>Izinkan</b> saat pop-up konfirmasi muncul di layar HP (panah 3).</li>
    </ol>""")
    parts.append(orig_fig("ss_setup_05_hp_usb_debug.png", "Panduan Visual HP Android: Ketuk Nomor Bentukan 7x (1), aktifkan USB Debugging (2), dan ketuk Izinkan saat kabel USB dicolokkan (3).", from_screenshots=True, max_h="54mm"))

    parts.append(sec("sec-4-4", "4.4 Menyiapkan Android Emulator &amp; Memilih Perangkat Target"))
    parts.append(def_alinea([
        "Jika kamu sedang tidak membawa kabel USB atau ingin menjajal aplikasi di bermacam ukuran layar tanpa membeli banyak ponsel fisik, kamu bisa menyiapkan ponsel virtual di layar laptop lewat fitur <i>Device Manager</i> bawaan Android Studio. Setelah ponsel fisik terhubung atau emulator menyala, periksa daftar layar siap pakai dari terminal memakai perintah <code>flutter devices</code>.",
    ]))
    parts.append(orig_fig("ss_setup_06_vscode_device.png", "Screenshot VS Code: Klik bilah pemilih perangkat di pojok kiri/kanan bawah (panah 1) untuk memilih HP Android, Emulator, atau Chrome.", from_screenshots=True, max_h="56mm"))
    parts.append(term_box(
        "Terminal: Melihat daftar perangkat &amp; memilih target jalankan aplikasi",
        "# Cek seluruh perangkat terhubung (HP fisik, Emulator, Chrome Desktop)\nflutter devices\n\n# Jika lebih dari satu layar aktif, pilih perangkat spesifik sesuai ID-nya\nflutter run -d chrome",
        "Tips: Di pojok kanan bawah jendela VS Code terdapat tombol pemilih perangkat (Device Selector) yang dapat diklik cukup dengan sekali tekan tanpa mengetik terminal."
    ))

    parts.append(ringkasan_bab(4, [
        "Pasang ekstensi <b>Flutter</b> di VS Code agar otomatis mendapatkan fitur deteksi error, format rapi, serta garis pemandu <b>UI Guides</b>.",
        "Menggunakan <b>HP Android fisik (USB Debugging)</b> jauh lebih hemat RAM daripada menjalankan Android Emulator.",
        "Gunakan perintah <code>flutter devices</code> atau panel kanan bawah VS Code untuk memastikan target layar sudah terbaca."
    ]))
    parts.append(latihan_bab(4, [
        "Fitur VS Code apa yang sangat menolong pemula saat memeriksa di mana letak pasangan tanda kurung buka dan kurung tutup <code>)</code> sebuah Widget?",
        "Di bagian mana pada menu Pengaturan HP Android kita mengetuk 7 kali untuk memunculkan menu Rahasia Pengembang?"
    ], "Aktifkan <code>dart.previewFlutterUiGuides</code> dan <code>editor.formatOnSave</code> di <code>settings.json</code> VS Code kamu, lalu sambungkan HP Android atau nyalakan Chrome/Emulator dan uji dengan mengetik <code>flutter devices</code> di terminal."))
    parts.append(chapter_close())

    # ==================== BAB 5 ====================
    parts.append(chapter_open(
        5,
        "Proyek Flutter Pertamaku &amp; Anatomi Folder Proyek",
        [
            "Semua persiapan teknis sudah beres! Di bab ini kamu akan segera merasakan momen paling seru seorang pembuat aplikasi: menciptakan proyek baru dari nol, membongkar isi foldernya agar tidak lagi asing, menguji keajaiban <i>Hot Reload</i>, dan menulis aplikasi pertamamu <b>Halo, Permata!</b>."
        ]
    ))

    parts.append(sec("sec-5-1", "5.1 Membuat Proyek Perdana dengan flutter create &amp; flutter run"))
    parts.append(def_alinea([
        "Bayangkan jika kamu harus menuliskan ribuan baris konfigurasi awal Android dan iOS secara manual setiap kali memulai ide aplikasi baru—pasti melelahkan! Untungnya Flutter menyediakan perintah generator otomatis bernama <code>flutter create</code> yang langsung merakitkan seluruh kerangka proyek beserta aplikasi demo penghitung angka siap pakai dalam hitungan detik.",
    ]))
    parts.append(term_box(
        "Terminal: Membuat folder proyek baru dan menjalankannya ke layar",
        "# Gunakan huruf kecil semua dan garis bawah (tanpa spasi atau tanda hubung '-')"
        "\nflutter create halo_permata\ncd halo_permata\nflutter run",
        "Proses <code>flutter run</code> pertama kali membutuhkan waktu agak lama (1–3 menit) karena Gradle menyiapkan komponen Android; eksekusi berikutnya jauh lebih cepat."
    ))
    parts.append(callout("danger", "Aturan Wajib Penamaan Proyek Flutter", "Nama proyek di perintah <code>flutter create</code> <b>wajib huruf kecil semua</b> tanpa spasi dan tanpa tanda minus <code>-</code> (pakai garis bawah <code>_</code> seperti <code>aplikasi_ku</code>, jangan <code>aplikasi-ku</code> atau <code>Aplikasi Ku</code>!)."))

    parts.append(sec("sec-5-2", "5.2 Peta Folder Proyek: lib/main.dart, pubspec.yaml, &amp; Lainnya"))
    parts.append(def_alinea([
        "Begitu membuka folder <code>halo_permata</code> di VS Code, pemula sering terintimidasi melihat puluhan folder dan file asing di sidebar kiri. Tenang—kamu tidak perlu mengerti semuanya hari ini; sembilan puluh persen harimu cukup berkutat di dua tempat paling vital, yaitu folder <code>lib/</code> tempat seluruh kode Dart berada dan berkas daftar belanja proyek bernama <code>pubspec.yaml</code>.",
    ]))
    parts.append(term_box(
        "Peta Folder Inti Proyek Flutter Pemula",
        "halo_permata/\n├── lib/\n│   └── main.dart      <-- JANTUNG UTAMA: tempat kita mengetik layar UI!\n├── assets/            <-- (Kita buat sendiri) tempat foto & ikon lokal\n├── android/           <-- Pengaturan teknis khusus Android (jarang disentuh)\n├── ios/               <-- Pengaturan teknis khusus iPhone\n├── test/              <-- Tempat skrip uji coba otomatis aplikasi\n└── pubspec.yaml       <-- Daftar registrasi paket tambahan, gambar, & font",
        "Hati-hati saat mengedit <code>pubspec.yaml</code>: setiap tingkat indentasi <b>wajib tepat 2 spasi</b> (jangan memakai tombol Tab yang tidak konsisten) agar tidak muncul pesan error!"
    ))

    parts.append(sec("sec-5-3", "5.3 Perbedaan Hot Reload (r), Hot Restart (R), dan Stop (q)"))
    parts.append(def_alinea([
        "Saat <code>flutter run</code> berjalan di terminal VS Code, sesi aplikasi tetap siaga mendengarkan perintah kilat satu tombol dari keyboardmu agar kamu tidak perlu mengulang proses kompilasi lambat dari awal setiap mengubah desain.",
    ]))
    parts.append(table_box(
        ["Tombol Terminal", "Nama Fitur", "Apa yang Terjadi &amp; Kapan Memakainya"],
        [
            ["Huruf kecil <code>r</code>", "<b>Hot Reload</b>", "Menyegarkan tampilan baru dalam <b>&lt; 1 detik</b> sambil menjaga isian data/variabel saat ini tetap ada. Pakai untuk gonta-ganti warna, teks, maupun margin."],
            ["Huruf kapital <code>R</code>", "<b>Hot Restart</b>", "Memulai ulang seluruh aplikasi dan variabel ke kondisi awal dari nol (~2 detik). Pakai bila kamu menambah variabel <code>State</code> atau memodifikasi fungsi <code>main()</code>."],
            ["Huruf <code>q</code>", "<b>Quit (Berhenti)</b>", "Menutup paksa sesi debug aplikasi dari HP atau emulator dengan bersih."],
        ],
        ["20%", "22%", "58%"]
    ))

    parts.append(sec("sec-5-4", "5.4 Praktik Kilat: Menulis Aplikasi Pertamaku &quot;Halo, Permata!&quot;"))
    parts.append(def_alinea([
        "Sekarang mari hapus kode bawaan yang terlalu panjang di file <code>lib/main.dart</code> dan gantikan dengan aplikasi pertamamu sendiri yang bersih, modern, serta mudah dipahami baris demi baris. Jalankan ulang dan tekan tombol <code>r</code> setiap kali kamu mencoba mengganti teks ucapannya.",
    ]))
    parts.append(code_box(
        "Dart: Kode penuh aplikasi pertamaku di lib/main.dart",
        'import \'package:flutter/material.dart\';\n\nvoid main() {\n  runApp(const AplikasiPertamaku());\n}\n\nclass AplikasiPertamaku extends StatelessWidget {\n  const AplikasiPertamaku({super.key});\n\n  @override\n  Widget build(BuildContext context) {\n    return MaterialApp(\n      debugShowCheckedModeBanner: false,\n      theme: ThemeData(\n        useMaterial3: true,\n        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF02569B)),\n      ),\n      home: Scaffold(\n        appBar: AppBar(\n          backgroundColor: const Color(0xFF02569B),\n          foregroundColor: Colors.white,\n          title: const Text(\'Aplikasi Pertamaku\'),\n        ),\n        body: Center(\n          child: Card(\n            margin: const EdgeInsets.all(20),\n            elevation: 0,\n            color: Colors.white,\n            shape: RoundedRectangleBorder(\n              borderRadius: BorderRadius.circular(16),\n              side: const BorderSide(color: Color(0xFFCBD5E1)),\n            ),\n            child: Padding(\n              padding: const EdgeInsets.all(24),\n              child: Column(\n                mainAxisSize: MainAxisSize.min,\n                children: [\n                  const CircleAvatar(\n                    radius: 30,\n                    backgroundColor: Color(0xFFE0F2FE),\n                    child: Icon(Icons.phone_android, size: 32, color: Color(0xFF02569B)),\n                  ),\n                  const SizedBox(height: 14),\n                  const Text(\n                    \'Halo, Permata!\',\n                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),\n                  ),\n                  const SizedBox(height: 6),\n                  const Text(\n                    \'Aplikasi Flutter pertamaku berhasil berjalan.\',\n                    textAlign: TextAlign.center,\n                    style: TextStyle(color: Colors.black54),\n                  ),\n                  const SizedBox(height: 16),\n                  ElevatedButton(\n                    onPressed: () {},\n                    child: const Text(\'Mulai Belajar\'),\n                  ),\n                ],\n              ),\n            ),\n          ),\n        ),\n      ),\n    );\n  }\n}',
        "Properti <code>debugShowCheckedModeBanner: false</code> menghilangkan pita merah bertuliskan <i>DEBUG</i> di sudut kanan atas agar tampilan makin rapi.",
        allow_break=True
    ))
    parts.append(ss_fig("ss_05_halo_flutter.png", "Screenshot: Hasil render nyata di mesin Flutter 3.50.1 dalam bingkai layar smartphone."))
    parts.append(table_box(
        ["Istilah Kode Flutter", "Apa Maksudnya?", "Kodingannya yang Mana? (Trik Huruf Besar vs Huruf Kecil)"],
        [
            ["<b>Import Paket Material</b>", "Meminjam seluruh koleksi Widget siap pakai desain Google ke dalam berkas ini.", "Baris pertama: <code>import 'package:flutter/material.dart';</code>."],
            ["<b>runApp(...)</b>", "Perintah pemanggil pertama dari Flutter untuk menyalakan dan melukis Widget teratas ke layar HP.", "<code>runApp(const AplikasiPertamaku());</code> di dalam <code>void main()</code>."],
            ["<b>Widget (Huruf Kapital)</b>", "Balok komponen pembentuk tampilan UI maupun pengatur jarak di layar.", "Semua nama berawalan huruf BESAR diikuti kurung <code>(...)</code>: <code>MaterialApp</code>, <code>Scaffold</code>, <code>AppBar</code>, <code>Center</code>, <code>Card</code>, <code>Padding</code>, <code>Column</code>, <code>Icon</code>, <code>Text</code>, <code>ElevatedButton</code>."],
            ["<b>Properti (Huruf Kecil + <code>:</code>)</b>", "Setelan atau tempat menaruh keterangan/anak di dalam sebuah Widget.", "Semua kata berawalan huruf KECIL diikuti titik dua <code>:</code>: <code>home:</code>, <code>appBar:</code>, <code>title:</code>, <code>body:</code>, <code>child:</code>, <code>children:</code>, <code>onPressed:</code>."],
            ["<b><code>child:</code> vs <code>children:</code></b>", "<code>child:</code> hanya memuat <b>1</b> Widget anak, sedangkan <code>children: [...]</code> memuat <b>daftar banyak</b> Widget.", "<code>Center(child: Card(...))</code> (tunggal) vs <code>Column(children: [CircleAvatar(...), SizedBox(...), Text(...)])</code> (daftar <code>[...]</code>)."],
            ["<b><code>const</code> (Konstan)</b>", "Menandai Widget statis yang isinya tetap supaya tidak dilukis ulang berulang kali dan menghemat RAM HP.", "<code>const Text('Halo, Permata!')</code> dan <code>const SizedBox(height: 14)</code>."],
        ],
        ["24%", "34%", "42%"]
    ))

    parts.append(ringkasan_bab(5, [
        "Gunakan <code>flutter create nama_proyek</code> berhuruf kecil dan garis bawah untuk merakit kerangka aplikasi baru.",
        "File kode layar utama kita ditulis di <code>lib/main.dart</code>, sementara file aset dan paket eksternal didaftarkan lewat <code>pubspec.yaml</code>.",
        "Tekan <code>r</code> untuk <b>Hot Reload</b> instan menjaga state, atau <code>R</code> untuk <b>Hot Restart</b> mulai dari nol."
    ]))
    parts.append(latihan_bab(5, [
        "Apa kesalahan paling umum pemula saat mengedit file <code>pubspec.yaml</code> yang menyebabkan proyek gagal mengunduh gambar/paket?",
        "Kapan kita wajib menekan huruf besar <code>R</code> (Hot Restart) ketimbang huruf kecil <code>r</code> (Hot Reload)?"
    ], "Ketik ulang kode <code>AplikasiPertamaku</code> di berkas <code>lib/main.dart</code>, jalankan di HP/Emulator/Chrome, lalu ubah warna biru menjadi warna hijau favoritmu dan tekan tombol <code>r</code> untuk menyaksikan layar langsung berubah dalam sekejap!"))
    parts.append(chapter_close())

    return "\n".join(parts)
