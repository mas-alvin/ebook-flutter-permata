# Belajar Flutter dari Nol

### Panduan Membangun Aplikasi Mobile untuk Pemula yang Sudah Mengenal Dart

---

## Kata Pengantar

Buku ini ditujukan untuk mahasiswa atau pemula yang sudah memiliki fondasi pemrograman Dart, tetapi belum pernah menggunakan Flutter. Pembaca diharapkan sudah memahami variabel, fungsi, class, dan konsep dasar null safety. Setelah menyelesaikan buku ini, pembaca diharapkan mampu memasang lingkungan pengembangan di Windows maupun Linux, membangun antarmuka aplikasi, mengelola state, mengambil data dari internet, menyimpan data secara lokal, serta merilis aplikasi ke perangkat Android.

**Cara membaca buku:** setiap bab memuat tujuan belajar, penjelasan konsep, contoh kode, latihan, dan ringkasan. Pembaca disarankan mengetik ulang setiap contoh kode, bukan hanya menyalinnya.

**Catatan versi:** Flutter dan Dart berkembang cepat. Perintah dan tampilan antarmuka pada buku ini mengacu pada versi stabil terbaru saat penulisan. Selalu cocokkan dengan dokumentasi resmi di docs.flutter.dev sebelum melakukan instalasi.

---

## Bagian I: Pengenalan Flutter

### Bab 1: Mengenal Flutter

*   1.1 Apa itu Flutter dan mengapa dipakai
*   1.2 Sejarah singkat dan posisi Flutter di ekosistem pengembangan
*   1.3 Konsep cross-platform: satu basis kode untuk Android, iOS, web, dan desktop
*   1.4 Hubungan Flutter dan Dart
*   1.5 Perbandingan singkat dengan React Native, Kotlin/Jetpack Compose, dan Swift/SwiftUI
*   1.6 Arsitektur Flutter secara garis besar: framework, engine, dan embedder

### Bab 2: Dart yang Perlu Dikuasai Sebelum Flutter

*   2.1 Ulasan singkat sintaks Dart
*   2.2 Null safety: nullable type, `?`, `!`, `??`, dan `?.`
*   2.3 Asynchronous programming: `Future`, `async`, `await`
*   2.4 `Stream` dan `StreamController`
*   2.5 Class, inheritance, abstract class, mixin, dan extension method
*   2.6 Generic, closure, dan higher-order function
*   2.7 Konstruktor `const` dan pentingnya dalam performa Flutter
*   2.8 Latihan: membuat class sederhana dengan operasi asynchronous

---

## Bagian II: Persiapan Lingkungan Pengembangan

### Bab 3: Persyaratan Sistem

*   3.1 Spesifikasi perangkat keras minimal dan yang dianjurkan
*   3.2 Persyaratan Windows: versi OS, virtualisasi, dan ruang penyimpanan
*   3.3 Persyaratan Linux: distribusi yang didukung, kernel, dan dukungan KVM
*   3.4 Gambaran perangkat lunak yang akan dipasang
*   3.5 Daftar periksa sebelum memulai

### Bab 4: Instalasi di Windows

*   4.1 Mengaktifkan Developer Mode dan virtualisasi di BIOS/UEFI
*   4.2 Memasang Git for Windows
*   4.3 Mengunduh Flutter SDK dalam bentuk arsip ZIP
*   4.4 Menempatkan SDK di folder tanpa spasi, misalnya `C:\src\flutter`
*   4.5 Menambahkan `flutter\bin` ke environment variable PATH
*   4.6 Memasang Android Studio dan Android SDK
*   4.7 Memasang Android command-line tools dan menerima lisensi dengan `flutter doctor --android-licenses`
*   4.8 Memasang Visual Studio Code beserta ekstensi Flutter dan Dart
*   4.9 Membuat dan menjalankan Android Emulator
*   4.10 Menjalankan `flutter doctor` dan membaca hasilnya
*   4.11 Mengatasi masalah umum di Windows

### Bab 5: Instalasi di Linux

*   5.1 Persiapan distribusi: pembaruan paket dan pemasangan dependensi dasar
    *   Contoh: `sudo apt update` dan `sudo apt install curl git unzip xz-utils zip libglu1-mesa`
*   5.2 Memasang Flutter SDK melalui Snap atau arsip `tar.xz`
*   5.3 Menambahkan Flutter ke PATH melalui berkas `~/.bashrc` atau `~/.zshrc`
*   5.4 Memasang Android Studio dari arsip `.tar.gz` atau Snap
*   5.5 Memasang Android SDK, command-line tools, dan menerima lisensi
*   5.6 Mengaktifkan KVM agar emulator Android berjalan lancar
    *   Menambahkan pengguna ke grup `kvm` dan memeriksa dukungan virtualisasi
*   5.7 Memasang Google Chrome untuk pengembangan web
*   5.8 Memasang dependensi untuk target desktop Linux: `clang`, `cmake`, `ninja-build`, `pkg-config`, `libgtk-3-dev`, `liblzma-dev`
*   5.9 Memasang Visual Studio Code atau editor pilihan lain
*   5.10 Menjalankan `flutter doctor` dan memahami keluaran diagnosisnya
*   5.11 Mengatasi masalah umum di Linux

### Bab 6: Menyiapkan Perangkat Fisik dan Editor

*   6.1 Mengaktifkan opsi pengembang dan USB debugging pada Android
*   6.2 Mengenali perangkat dengan `flutter devices`
*   6.3 Konfigurasi VS Code: ekstensi, format on save, dan debugging
*   6.4 Pengenalan Android Studio sebagai alternatif editor

### Bab 7: Verifikasi dan Pemecahan Masalah

*   7.1 Membaca hasil `flutter doctor -v`
*   7.2 Kesalahan yang paling sering terjadi dan cara mengatasinya
*   7.3 Cara mencari bantuan: dokumentasi resmi, Stack Overflow, dan forum komunitas

---

## Bagian III: Fondasi Flutter

### Bab 8: Proyek Pertama

*   8.1 Membuat proyek dengan `flutter create`
*   8.2 Memahami struktur folder: `lib/`, `android/`, `ios/`, `test/`, `pubspec.yaml`
*   8.3 Membaca dan mengatur `pubspec.yaml`
*   8.4 Menjalankan aplikasi pertama di emulator
*   8.5 Hot reload dan hot restart: perbedaan dan kapan digunakan
*   8.6 Membedakan mode debug, profile, dan release

### Bab 9: Konsep Widget

*   9.1 Semua hal adalah widget
*   9.2 `StatelessWidget` dan `StatefulWidget`
*   9.3 Metode `build()` dan kapan ia dipanggil
*   9.4 `BuildContext` dan pohon widget
*   9.5 Perbedaan widget, element, dan render object (tingkat pengantar)
*   9.6 Latihan: membuat widget kustom yang dapat digunakan kembali

### Bab 10: Layout Dasar

*   10.1 `Container`, `Padding`, `Margin`, dan `SizedBox`
*   10.2 `Row`, `Column`, dan konsep `mainAxisAlignment` serta `crossAxisAlignment`
*   10.3 `Expanded`, `Flexible`, dan pembagian ruang
*   10.4 `Stack` dan `Positioned`
*   10.5 `Center`, `Align`, dan `Spacer`
*   10.6 Membaca error overflow dan cara memperbaikinya
*   10.7 Latihan: membangun kartu profil sederhana

### Bab 11: Widget Umum

*   11.1 `Text` dan `TextStyle`
*   11.2 `Image` dari aset lokal dan jaringan
*   11.3 `Icon` dan `IconButton`
*   11.4 `ElevatedButton`, `TextButton`, `OutlinedButton`
*   11.5 `TextField` dan `TextEditingController`
*   11.6 `ListView`, `ListView.builder`, dan `GridView`
*   11.7 `Card`, `ListTile`, dan `Divider`
*   11.8 Mengelola aset dengan `pubspec.yaml`

### Bab 12: Theming dan Material Design

*   12.1 Pengenalan Material Design 3
*   12.2 `ThemeData`, `ColorScheme`, dan `useMaterial3`
*   12.3 Mode terang dan gelap
*   12.4 Menggunakan `Theme.of(context)` secara konsisten
*   12.5 Membuat tema kustom untuk aplikasi

### Bab 13: Navigasi

*   13.1 `Navigator`, `push`, dan `pop`
*   13.2 Named routes dan `onGenerateRoute`
*   13.3 Mengirim dan menerima data antarhalaman
*   13.4 Pengenalan `go_router` untuk navigasi deklaratif
*   13.5 Deep link dan URL pada aplikasi web (pengantar)

---

## Bagian IV: State Management dan Pengelolaan Data

### Bab 14: State Lokal

*   14.1 Konsep state dan mengapa UI perlu diperbarui
*   14.2 `setState` dan batasannya
*   14.3 Siklus hidup `StatefulWidget`: `initState`, `didChangeDependencies`, `dispose`
*   14.4 Latihan: aplikasi penghitung dan daftar tugas sederhana

### Bab 15: State Global dan Pola Arsitektur

*   15.1 Masalah prop drilling
*   15.2 `InheritedWidget` sebagai dasar mekanisme state
*   15.3 `Provider` dan `ChangeNotifier`
*   15.4 `Riverpod` sebagai pengembangan dari Provider
*   15.5 BLoC dan Cubit: konsep event, state, dan stream
*   15.6 Memilih pendekatan yang sesuai dengan ukuran proyek
*   15.7 Latihan: memigrasikan aplikasi daftar tugas ke Provider

### Bab 16: Formulir dan Validasi

*   16.1 `Form`, `GlobalKey<FormState>`, dan `FormField`
*   16.2 Validator dan pesan kesalahan
*   16.3 Mengambil dan mengirim data formulir
*   16.4 Keyboard, `TextInputType`, dan fokus

### Bab 17: Operasi Asynchronous di UI

*   17.1 `FutureBuilder` dan penanganan state loading, error, serta data
*   17.2 `StreamBuilder` untuk data real-time
*   17.3 Menghindari operasi async yang berjalan setelah widget dihapus (`mounted`)
*   17.4 Latihan: menampilkan daftar dengan indikator loading

### Bab 18: Jaringan dan REST API

*   18.1 Konsep HTTP: method, status code, header, dan body
*   18.2 Paket `http` dan `dio`
*   18.3 Membaca dan menulis JSON dengan `dart:convert`
*   18.4 Membuat model data dengan `fromJson` dan `toJson`
*   18.5 Otomatisasi serialisasi dengan `json_serializable` (pengantar)
*   18.6 Menangani error jaringan dan timeout
*   18.7 Latihan: menampilkan data dari API publik

### Bab 19: Penyimpanan Lokal

*   19.1 `shared_preferences` untuk data sederhana
*   19.2 `sqflite` untuk database relasional SQLite
*   19.3 `Hive` atau `Isar` untuk penyimpanan NoSQL lokal
*   19.4 `path_provider` dan membaca berkas di perangkat
*   19.5 Memilih media penyimpanan yang tepat

### Bab 20: Packages dan Pub.dev

*   20.1 Cara mencari dan menilai paket di pub.dev
*   20.2 Menambahkan dan memperbarui dependensi dengan `flutter pub`
*   20.3 Membaca `pubspec.lock` dan memahami versi
*   20.4 Dependency override dan masalah konflik versi

---

## Bagian V: Fitur Lanjutan

### Bab 21: Animasi

*   21.1 `AnimatedContainer` dan `AnimatedOpacity`
*   21.2 `AnimationController`, `Tween`, dan `CurvedAnimation`
*   21.3 Hero animation antarhalaman
*   21.4 Transisi halaman kustom

### Bab 22: Gesture dan Interaksi

*   22.1 `GestureDetector` dan `InkWell`
*   22.2 `Dismissible` dan `Draggable`
*   22.3 `RefreshIndicator` dan `ScrollController`

### Bab 23: Custom Painting

*   23.1 `CustomPainter` dan `Canvas`
*   23.2 Membuat grafik sederhana

### Bab 24: Integrasi dengan Fitur Perangkat

*   24.1 Izin (permission) dengan `permission_handler`
*   24.2 Kamera dan galeri dengan `image_picker`
*   24.3 Lokasi (GPS) dengan `geolocator`
*   24.4 Notifikasi lokal
*   24.5 Platform channels: memanggil kode native Kotlin atau Swift

### Bab 25: Firebase

*   25.1 Membuat proyek Firebase dan menghubungkannya dengan FlutterFire CLI
*   25.2 Firebase Authentication (login email dan Google)
*   25.3 Cloud Firestore untuk penyimpanan data real-time
*   25.4 Firebase Cloud Messaging untuk notifikasi push (pengantar)

### Bab 26: Internasionalisasi dan Aksesibilitas

*   26.1 `flutter_localizations` dan file ARB
*   26.2 Mendukung beberapa bahasa
*   26.3 Semantics dan pembacaan layar untuk aksesibilitas

### Bab 27: Pengujian

*   27.1 Pentingnya pengujian dalam pengembangan aplikasi
*   27.2 Unit test dengan paket `test`
*   27.3 Widget test dengan `flutter_test`
*   27.4 Integration test
*   27.5 Mocking dengan `mockito` atau `mocktail`

### Bab 28: Performa dan Debugging

*   28.1 Flutter DevTools: Widget Inspector, Performance, dan Memory
*   28.2 Mengurangi rebuild yang tidak perlu
*   28.3 Penggunaan `const` dan `ListView.builder` untuk daftar panjang
*   28.4 Membaca log dan breakpoint di VS Code

### Bab 29: Konfigurasi Lingkungan dan Flavor

*   29.1 Memisahkan lingkungan development, staging, dan production
*   29.2 Flavor pada Android dan iOS
*   29.3 Menyimpan kunci API dengan aman (`--dart-define` dan `.env`)

---

## Bagian VI: Rilis Aplikasi

### Bab 30: Persiapan Rilis Android

*   30.1 Mengatur `applicationId` dan nama aplikasi
*   30.2 Membuat keystore dengan `keytool`
*   30.3 Konfigurasi `key.properties` dan `build.gradle`
*   30.4 Membuat ikon aplikasi dan splash screen

### Bab 31: Membangun dan Mendistribusikan Aplikasi

*   31.1 `flutter build apk` dan `flutter build appbundle`
*   31.2 Mengunggah ke Google Play Console
*   31.3 Membangun target web dan desktop
*   31.4 Catatan tentang iOS: kebutuhan perangkat macOS dan akun Apple Developer
*   31.5 Pengenalan CI/CD dengan GitHub Actions

---

## Bagian VII: Proyek Praktik

### Bab 32: Proyek Mini

*   32.1 Proyek 1: Aplikasi daftar tugas (to-do list) dengan penyimpanan lokal
*   32.2 Proyek 2: Aplikasi catatan harian dengan autentikasi Firebase
*   32.3 Proyek 3: Aplikasi cuaca yang mengambil data dari API publik
*   32.4 Proyek 4: Aplikasi katalog produk sederhana dengan keranjang belanja
*   32.5 Proyek 5: Aplikasi kuis dengan animasi dan state management

### Bab 33: Menuju Level Berikutnya

*   33.1 Arsitektur bersih (clean architecture) untuk aplikasi Flutter
*   33.2 Menyiapkan portofolio
*   33.3 Sumber belajar lanjutan dan komunitas

---

## Lampiran

*   **Lampiran A:** Glosarium istilah Flutter dan Dart
*   **Lampiran B:** Cheat sheet perintah `flutter` dan `dart` yang sering dipakai
*   **Lampiran C:** Daftar widget yang paling sering digunakan beserta fungsinya
*   **Lampiran D:** Daftar kesalahan umum (common errors) dan solusinya
*   **Lampiran E:** Sumber belajar resmi: docs.flutter.dev, dart.dev, pub.dev, dan Flutter DevTools

---

## Catatan Penulisan untuk Penulis Buku

1.  Setiap bab sebaiknya berisi 3 sampai 6 subbab dengan contoh kode yang bisa dijalankan.
2.  Bagian instalasi (Bab 4 dan 5) perlu diuji ulang pada setiap pembaruan besar Flutter.
3.  Untuk bab yang membahas Firebase, tambahkan catatan biaya dan batas gratis (free tier).
4.  Gunakan tangkapan layar pada langkah instalasi yang rumit, terutama pengaturan PATH dan Android SDK.
5.  Sertakan kode lengkap pada Proyek Praktik agar pembaca dapat membandingkan hasil mereka.