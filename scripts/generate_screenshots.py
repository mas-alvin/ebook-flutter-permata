#!/usr/bin/env python3
"""
Generate authentic Flutter 3.50.1 Material 3 widget golden PNG renders directly from real Dart
widgets matching every code snippet in BUKU AJAR FLUTTER PERMATA, then frame each screen inside a
minimal clean light mobile phone shell without changing any pixel of the rendered Flutter UI.
Also renders crisp beginner vector analogy illustrations into assets/illustrations/ if missing.
"""

import os
import shutil
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SS_DIR = os.path.join(ROOT, "assets", "screenshots")
ILLUS_DIR = os.path.join(ROOT, "assets", "illustrations")
ORIG_DIR = os.path.join(ROOT, "assets", "original")
FLUTTER_FONTS_DIR = "/home/dev-alvin/development/flutter/bin/cache/artifacts/material_fonts"
CHROME = "/usr/bin/google-chrome"

os.makedirs(SS_DIR, exist_ok=True)
os.makedirs(ILLUS_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. Authentic Flutter Golden Widget Test Suite (uses REAL Flutter SDK)
# ---------------------------------------------------------------------------
PUBSPEC_YAML = """name: flutter_book_previews
description: Authentic UI golden generator for BUKU AJAR FLUTTER PERMATA.
publish_to: none
version: 1.0.0

environment:
  sdk: ">=3.0.0 <4.0.0"

dependencies:
  flutter:
    sdk: flutter

dev_dependencies:
  flutter_test:
    sdk: flutter
"""

GOLDEN_TEST_DART = r'''
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

const String _fontDir = '/home/dev-alvin/development/flutter/bin/cache/artifacts/material_fonts';

Future<void> _loadBookFonts() async {
  Future<ByteData> readFont(String name) async {
    final bytes = await File('$_fontDir/$name').readAsBytes();
    return ByteData.view(bytes.buffer);
  }

  final roboto = FontLoader('Roboto')
    ..addFont(readFont('Roboto-Regular.ttf'))
    ..addFont(readFont('Roboto-Medium.ttf'))
    ..addFont(readFont('Roboto-Bold.ttf'));
  await roboto.load();

  final icons = FontLoader('MaterialIcons')
    ..addFont(readFont('MaterialIcons-Regular.otf'));
  await icons.load();
}

Future<void> _pumpAndSave(
  WidgetTester tester,
  Widget child,
  String outFile, {
  Size size = const Size(360, 480),
}) async {
  debugDisableShadows = false;
  tester.view.physicalSize = Size(size.width * 2, size.height * 2);
  tester.view.devicePixelRatio = 2.0;
  addTearDown(() {
    debugDisableShadows = true;
    tester.view.resetPhysicalSize();
    tester.view.resetDevicePixelRatio();
  });

  await tester.pumpWidget(
    MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        fontFamily: 'Roboto',
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF02569B)),
        scaffoldBackgroundColor: const Color(0xFFF8FAFC),
      ),
      home: RepaintBoundary(
        key: const ValueKey('capture_root'),
        child: child,
      ),
    ),
  );
  await tester.pumpAndSettle();
  await expectLater(
    find.byKey(const ValueKey('capture_root')),
    matchesGoldenFile(outFile),
  );
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  setUpAll(() async {
    await _loadBookFonts();
  });

  testWidgets('05_halo_flutter', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(
          backgroundColor: const Color(0xFF02569B),
          foregroundColor: Colors.white,
          title: const Text('Aplikasi Pertamaku'),
        ),
        body: Center(
          child: Card(
            margin: const EdgeInsets.all(20),
            elevation: 0,
            color: Colors.white,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(16),
              side: const BorderSide(color: Color(0xFFCBD5E1)),
            ),
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  const CircleAvatar(
                    radius: 30,
                    backgroundColor: Color(0xFFE0F2FE),
                    child: Icon(Icons.phone_android, size: 32, color: Color(0xFF02569B)),
                  ),
                  const SizedBox(height: 14),
                  const Text(
                    'Halo, Permata!',
                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
                  ),
                  const SizedBox(height: 6),
                  const Text(
                    'Aplikasi Flutter pertamaku berhasil berjalan.',
                    textAlign: TextAlign.center,
                    style: TextStyle(color: Colors.black54),
                  ),
                  const SizedBox(height: 16),
                  ElevatedButton(
                    onPressed: () {},
                    child: const Text('Mulai Belajar'),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
      'raw/ss_05_halo_flutter.png',
      size: const Size(360, 400),
    );
  });

  testWidgets('06_scaffold_dasar', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(
          backgroundColor: const Color(0xFF02569B),
          foregroundColor: Colors.white,
          title: const Text('Rangka Layar Scaffold'),
        ),
        body: const Center(
          child: Text(
            'Ini Area Body Utama',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.w500),
          ),
        ),
        floatingActionButton: FloatingActionButton(
          onPressed: () {},
          backgroundColor: const Color(0xFF02569B),
          foregroundColor: Colors.white,
          child: const Icon(Icons.add),
        ),
      ),
      'raw/ss_06_scaffold_dasar.png',
      size: const Size(360, 320),
    );
  });

  testWidgets('06_kartu_sapaan', (tester) async {
    Widget kartuSapaan(String nama, String peran) {
      return Card(
        margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        child: ListTile(
          leading: CircleAvatar(
            backgroundColor: const Color(0xFF02569B),
            foregroundColor: Colors.white,
            child: Text(nama[0]),
          ),
          title: Text(nama, style: const TextStyle(fontWeight: FontWeight.bold)),
          subtitle: Text(peran),
        ),
      );
    }

    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Daftar Anggota')),
        body: Column(
          children: [
            const SizedBox(height: 8),
            kartuSapaan('Rina Putri', 'Mahasiswa Informatika'),
            kartuSapaan('Budi Santoso', 'Pemula Belajar Flutter'),
          ],
        ),
      ),
      'raw/ss_06_kartu_sapaan.png',
      size: const Size(360, 260),
    );
  });

  testWidgets('07_container_box', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        body: Center(
          child: Container(
            margin: const EdgeInsets.all(20),
            padding: const EdgeInsets.all(18),
            decoration: BoxDecoration(
              color: const Color(0xFFE0F2FE),
              border: Border.all(color: const Color(0xFF02569B), width: 2),
              borderRadius: BorderRadius.circular(14),
            ),
            child: const Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Text(
                  'Kotak Container Rapi',
                  style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Color(0xFF0F172A)),
                ),
                SizedBox(height: 6),
                Text(
                  'Padding di dalam garis, Margin di luar kotak',
                  textAlign: TextAlign.center,
                  style: TextStyle(color: Color(0xFF334155)),
                ),
              ],
            ),
          ),
        ),
      ),
      'raw/ss_07_container_box.png',
      size: const Size(360, 200),
    );
  });

  testWidgets('07_row_column', (tester) async {
    Widget tombolMenu(IconData ikon, String label) {
      return Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(ikon, color: const Color(0xFF02569B), size: 28),
          const SizedBox(height: 6),
          Text(label, style: const TextStyle(fontWeight: FontWeight.w500)),
        ],
      );
    }

    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Menu Row & Column')),
        body: Padding(
          padding: const EdgeInsets.all(20),
          child: Card(
            child: Padding(
              padding: const EdgeInsets.symmetric(vertical: 18, horizontal: 12),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceAround,
                children: [
                  tombolMenu(Icons.home, 'Beranda'),
                  tombolMenu(Icons.menu_book, 'Materi'),
                  tombolMenu(Icons.person, 'Profil'),
                ],
              ),
            ),
          ),
        ),
      ),
      'raw/ss_07_row_column.png',
      size: const Size(360, 210),
    );
  });

  testWidgets('07_stack_badge', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        body: Center(
          child: Stack(
            children: [
              Container(
                width: 280,
                height: 130,
                padding: const EdgeInsets.all(18),
                decoration: BoxDecoration(
                  color: const Color(0xFF02569B),
                  borderRadius: BorderRadius.circular(14),
                ),
                child: const Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  mainAxisAlignment: MainAxisAlignment.end,
                  children: [
                    Text(
                      'Kelas Flutter Pemula',
                      style: TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
                    ),
                    SizedBox(height: 4),
                    Text('Belajar tata letak langkah demi langkah', style: TextStyle(color: Colors.white70)),
                  ],
                ),
              ),
              Positioned(
                top: 12,
                right: 12,
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                  decoration: BoxDecoration(
                    color: Colors.amber,
                    borderRadius: BorderRadius.circular(20),
                  ),
                  child: const Text(
                    'BARU',
                    style: TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: Colors.black87),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
      'raw/ss_07_stack_badge.png',
      size: const Size(360, 190),
    );
  });

  testWidgets('08_buttons_card', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Jenis Tombol Flutter')),
        body: Padding(
          padding: const EdgeInsets.all(16),
          child: Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  ElevatedButton.icon(
                    onPressed: () {},
                    icon: const Icon(Icons.save),
                    label: const Text('Simpan Data'),
                  ),
                  const SizedBox(height: 10),
                  OutlinedButton.icon(
                    onPressed: () {},
                    icon: const Icon(Icons.edit),
                    label: const Text('Edit Profil'),
                  ),
                  const SizedBox(height: 6),
                  TextButton(
                    onPressed: () {},
                    child: const Text('Lewati Langkah Ini'),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
      'raw/ss_08_buttons_card.png',
      size: const Size(360, 310),
    );
  });

  testWidgets('08_kartu_magang', (tester) async {
    await _pumpAndSave(
      tester,
      Scaffold(
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Card(
              elevation: 0,
              color: Colors.white,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(14),
                side: const BorderSide(color: Color(0xFFCBD5E1)),
              ),
              child: const Padding(
                padding: EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                child: Row(
                  children: [
                    CircleAvatar(
                      radius: 24,
                      backgroundColor: Color(0xFFE0F2FE),
                      child: Icon(Icons.person, color: Color(0xFF02569B)),
                    ),
                    SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('Alfiansyah', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
                          SizedBox(height: 2),
                          Text('Peserta Magang Mobile UI', style: TextStyle(color: Colors.grey, fontSize: 13)),
                        ],
                      ),
                    ),
                    Icon(Icons.chevron_right, color: Colors.blueGrey),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
      'raw/ss_08_kartu_magang.png',
      size: const Size(360, 140),
    );
  });

  testWidgets('09_listview_kontak', (tester) async {
    final anggota = ['Rina Putri', 'Budi Santoso', 'Dewi Lestari', 'Andi Wijaya'];
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Anggota Kelas Flutter')),
        body: ListView.separated(
          padding: const EdgeInsets.symmetric(vertical: 8),
          itemCount: anggota.length,
          separatorBuilder: (_, __) => const Divider(height: 1),
          itemBuilder: (context, index) {
            return ListTile(
              leading: CircleAvatar(child: Text(anggota[index][0])),
              title: Text(anggota[index], style: const TextStyle(fontWeight: FontWeight.w600)),
              subtitle: Text('Peserta #${index + 1}'),
              trailing: const Icon(Icons.arrow_forward_ios, size: 15),
            );
          },
        ),
      ),
      'raw/ss_09_listview_kontak.png',
      size: const Size(360, 320),
    );
  });

  testWidgets('09_gridview_katalog', (tester) async {
    final modul = [
      ('Dasar Dart', Icons.code),
      ('Tata Letak', Icons.grid_view),
      ('State UI', Icons.bolt),
      ('REST API', Icons.cloud_download),
    ];
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Modul Belajar')),
        body: GridView.builder(
          padding: const EdgeInsets.all(14),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 2,
            crossAxisSpacing: 10,
            mainAxisSpacing: 10,
            childAspectRatio: 1.4,
          ),
          itemCount: modul.length,
          itemBuilder: (context, i) {
            return Card(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Icon(modul[i].$2, size: 28, color: const Color(0xFF02569B)),
                  const SizedBox(height: 8),
                  Text(modul[i].$1, style: const TextStyle(fontWeight: FontWeight.bold)),
                ],
              ),
            );
          },
        ),
      ),
      'raw/ss_09_gridview_katalog.png',
      size: const Size(360, 310),
    );
  });

  testWidgets('12_todo_app', (tester) async {
    final tugas = ['Setup Flutter SDK', 'Belajar Widget Dasar', 'Praktik Row & Column'];
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Daftar Tugas Harian')),
        body: ListView.builder(
          itemCount: tugas.length,
          itemBuilder: (context, index) {
            return ListTile(
              leading: const Icon(Icons.check_circle_outline, color: Colors.blue),
              title: Text(tugas[index]),
            );
          },
        ),
        floatingActionButton: FloatingActionButton(
          onPressed: () {},
          child: const Icon(Icons.add),
        ),
      ),
      'raw/ss_12_todo_app.png',
      size: const Size(360, 290),
    );
  });

  testWidgets('13_form_validasi', (tester) async {
    final formKey = GlobalKey<FormState>();
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(title: const Text('Formulir Pendaftaran')),
        body: Padding(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TextFormField(
                  initialValue: 'Rina Putri',
                  decoration: const InputDecoration(
                    labelText: 'Nama Lengkap',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.person),
                  ),
                ),
                const SizedBox(height: 12),
                TextFormField(
                  initialValue: 'rina.gmail.com',
                  decoration: const InputDecoration(
                    labelText: 'Alamat Email',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.email),
                  ),
                  validator: (v) => (v == null || !v.contains('@')) ? 'Email wajib memakai tanda @' : null,
                ),
                const SizedBox(height: 16),
                ElevatedButton(
                  onPressed: () => formKey.currentState?.validate(),
                  child: const Text('Daftar Sekarang'),
                ),
              ],
            ),
          ),
        ),
      ),
      'raw/ss_13_form_validasi.png',
      size: const Size(360, 315),
    );
    await tester.tap(find.text('Daftar Sekarang'));
    await tester.pumpAndSettle();
    await expectLater(
      find.byKey(const ValueKey('capture_root')),
      matchesGoldenFile('raw/ss_13_form_validasi.png'),
    );
  });

  testWidgets('16_proyek_akhir', (tester) async {
    final catatan = [
      ('Widget Tree & Build', 'Materi Bab 6'),
      ('Row, Column & Stack', 'Materi Bab 7'),
      ('StatefulWidget & setState', 'Materi Bab 12'),
    ];
    await _pumpAndSave(
      tester,
      Scaffold(
        appBar: AppBar(
          backgroundColor: const Color(0xFF02569B),
          foregroundColor: Colors.white,
          title: const Text('CatatKu — Belajar Flutter'),
        ),
        body: Padding(
          padding: const EdgeInsets.all(14),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                decoration: BoxDecoration(
                  color: const Color(0xFFE0F2FE),
                  borderRadius: BorderRadius.circular(10),
                ),
                child: const Row(
                  children: [
                    Icon(Icons.menu_book, color: Color(0xFF02569B)),
                    SizedBox(width: 8),
                    Text('3 Catatan Belajar Tersimpan', style: TextStyle(fontWeight: FontWeight.bold)),
                  ],
                ),
              ),
              const SizedBox(height: 10),
              Expanded(
                child: ListView.builder(
                  itemCount: catatan.length,
                  itemBuilder: (_, i) => Card(
                    margin: const EdgeInsets.only(bottom: 8),
                    child: ListTile(
                      leading: const Icon(Icons.note_alt, color: Color(0xFF02569B)),
                      title: Text(catatan[i].$1, style: const TextStyle(fontWeight: FontWeight.w600)),
                      subtitle: Text(catatan[i].$2),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
        floatingActionButton: FloatingActionButton.extended(
          onPressed: () {},
          icon: const Icon(Icons.add),
          label: const Text('Tambah'),
        ),
      ),
      'raw/ss_16_proyek_akhir.png',
      size: const Size(360, 445),
    );
  });
}
'''


def frame_mobile_png(raw_png_path: str, out_png_path: str):
    """Wrap raw Flutter rendered widget PNG in a crisp, clean light smartphone bezel."""
    img = Image.open(raw_png_path).convert("RGBA")
    scale_w = 540
    ratio = scale_w / img.width
    content_h = int(round(img.height * ratio))
    img_resized = img.resize((scale_w, content_h), Image.Resampling.LANCZOS)

    pad_x = 14
    top_bezel = 34
    bot_bezel = 20
    canvas_w = scale_w + pad_x * 2
    canvas_h = content_h + top_bezel + bot_bezel

    canvas = Image.new("RGBA", (canvas_w, canvas_h), (255, 255, 255, 0))
    draw = ImageDraw.Draw(canvas)

    # Outer sleek light phone frame
    draw.rounded_rectangle(
        [1, 1, canvas_w - 2, canvas_h - 2],
        radius=26,
        fill=(248, 250, 252, 255),
        outline=(148, 163, 184, 255),
        width=2,
    )
    # Inner screen border
    draw.rectangle(
        [pad_x - 1, top_bezel - 1, pad_x + scale_w, top_bezel + content_h],
        outline=(203, 213, 225, 255),
        width=1,
    )

    # Minimal status bar (time + speaker notch + signal dots)
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 12
        )
    except Exception:
        font = ImageFont.load_default()
    draw.text((pad_x + 8, 11), "09:41", fill=(51, 65, 85, 255), font=font)
    # Speaker pill
    draw.rounded_rectangle(
        [canvas_w // 2 - 28, 12, canvas_w // 2 + 28, 20],
        radius=4,
        fill=(203, 213, 225, 255),
    )
    # Tiny WiFi/battery indicator
    bx = canvas_w - pad_x - 26
    draw.rounded_rectangle([bx, 12, bx + 20, 22], radius=2, outline=(71, 85, 105, 255), width=1)
    draw.rectangle([bx + 2, 14, bx + 15, 20], fill=(16, 185, 129, 255))

    canvas.paste(img_resized, (pad_x, top_bezel), img_resized)
    # Bottom gesture home pill
    draw.rounded_rectangle(
        [canvas_w // 2 - 36, canvas_h - 12, canvas_w // 2 + 36, canvas_h - 8],
        radius=2,
        fill=(148, 163, 184, 255),
    )
    canvas.convert("RGB").save(out_png_path, quality=95)


def generate_real_flutter_screenshots():
    harness = tempfile.mkdtemp(prefix="flutter_book_goldens_")
    try:
        test_dir = os.path.join(harness, "test")
        raw_dir = os.path.join(test_dir, "raw")
        os.makedirs(raw_dir, exist_ok=True)
        with open(os.path.join(harness, "pubspec.yaml"), "w") as f:
            f.write(PUBSPEC_YAML)
        with open(os.path.join(test_dir, "book_previews_test.dart"), "w") as f:
            f.write(GOLDEN_TEST_DART)

        subprocess.run(["flutter", "pub", "get", "--offline"], cwd=harness, check=True)
        subprocess.run(
            ["flutter", "test", "--update-goldens", "test/book_previews_test.dart"],
            cwd=harness,
            check=True,
        )

        for fname in sorted(os.listdir(raw_dir)):
            if fname.endswith(".png"):
                frame_mobile_png(
                    os.path.join(raw_dir, fname),
                    os.path.join(SS_DIR, fname),
                )
        print(f"Generated {len(os.listdir(SS_DIR))} authentic Flutter screenshots in {SS_DIR}")
    finally:
        shutil.rmtree(harness, ignore_errors=True)


# ---------------------------------------------------------------------------
# 2. Clean Minimalist Educational Vector Analogies (when API AI unavailable)
# ---------------------------------------------------------------------------
def _chrome_svg_png(svg_inner: str, out_png: str, w: int = 960, h: int = 440):
    html_doc = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
html, body {{ margin: 0; padding: 0; background: #ffffff; width: {w}px; height: {h}px; overflow: hidden; }}
</style></head><body>{svg_inner}</body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html_doc)
        tmp_html = f.name
    try:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size={w},{h}",
                f"--screenshot={out_png}",
                f"file://{tmp_html}",
            ],
            check=True,
            capture_output=True,
        )
    finally:
        os.remove(tmp_html)


def generate_beginner_vector_analogies():
    specs = {
        "ai_dart_variabel_fungsi.png": (960, 400, """
<svg viewBox="0 0 960 400" width="960" height="400" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, Arial, sans-serif">
  <rect width="960" height="400" fill="#ffffff"/>
  <line x1="480" y1="24" x2="480" y2="376" stroke="#e2e8f0" stroke-width="2"/>
  <text x="240" y="42" text-anchor="middle" font-size="22" font-weight="bold" fill="#0f3a60">VARIABEL (Kotak Berlabel)</text>
  <text x="240" y="66" text-anchor="middle" font-size="14" fill="#475569">Menyimpan satu nilai supaya mudah dipanggil lagi</text>
  <rect x="44" y="92" width="122" height="190" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
  <text x="105" y="122" text-anchor="middle" font-size="14" font-weight="bold" fill="#1d4ed8">Teks (String)</text>
  <rect x="58" y="142" width="94" height="58" rx="8" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
  <text x="105" y="177" text-anchor="middle" font-size="18" font-weight="bold" fill="#b82020">"Rina"</text>
  <text x="105" y="246" text-anchor="middle" font-size="13" fill="#0f172a">Label kotak:</text>
  <text x="105" y="266" text-anchor="middle" font-size="15" font-weight="bold" fill="#18147c">nama</text>

  <rect x="180" y="92" width="122" height="190" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2"/>
  <text x="241" y="122" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Angka (int)</text>
  <rect x="194" y="142" width="94" height="58" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="241" y="178" text-anchor="middle" font-size="22" font-weight="bold" fill="#0451a5">19</text>
  <text x="241" y="246" text-anchor="middle" font-size="13" fill="#0f172a">Label kotak:</text>
  <text x="241" y="266" text-anchor="middle" font-size="15" font-weight="bold" fill="#18147c">umur</text>

  <rect x="316" y="92" width="122" height="190" rx="14" fill="#fffbeb" stroke="#f59e0b" stroke-width="2"/>
  <text x="377" y="122" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Benar/Salah</text>
  <rect x="330" y="142" width="94" height="58" rx="8" fill="#ffffff" stroke="#fcd34d" stroke-width="1.5"/>
  <text x="377" y="177" text-anchor="middle" font-size="18" font-weight="bold" fill="#008000">true</text>
  <text x="377" y="246" text-anchor="middle" font-size="13" fill="#0f172a">Label kotak:</text>
  <text x="377" y="266" text-anchor="middle" font-size="15" font-weight="bold" fill="#18147c">lulus</text>

  <text x="240" y="346" text-anchor="middle" font-size="14" fill="#334155">Analogi: Kotak transparan berisi data sesuai jenisnya</text>

  <text x="720" y="42" text-anchor="middle" font-size="22" font-weight="bold" fill="#0f3a60">FUNGSI (Mesin Pengolah)</text>
  <text x="720" y="66" text-anchor="middle" font-size="14" fill="#475569">Menerima bahan (parameter), mengolah, lalu keluar hasil</text>

  <rect x="515" y="128" width="96" height="44" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="563" y="155" text-anchor="middle" font-size="15" font-weight="bold" fill="#0c4a6e">Input: 5</text>
  <rect x="515" y="192" width="96" height="44" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="563" y="219" text-anchor="middle" font-size="15" font-weight="bold" fill="#0c4a6e">Input: 3</text>

  <path d="M611 150 L656 172" stroke="#02569b" stroke-width="3" fill="none"/>
  <path d="M611 214 L656 192" stroke="#02569b" stroke-width="3" fill="none"/>

  <rect x="658" y="126" width="136" height="118" rx="18" fill="#02569b"/>
  <text x="726" y="176" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">tambah()</text>
  <text x="726" y="204" text-anchor="middle" font-size="14" fill="#bae6fd">Proses a + b</text>

  <line x1="794" y1="185" x2="836" y2="185" stroke="#16a34a" stroke-width="3"/>
  <polygon points="834,178 848,185 834,192" fill="#16a34a"/>

  <rect x="850" y="145" width="84" height="80" rx="14" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="892" y="176" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">return</text>
  <text x="892" y="206" text-anchor="middle" font-size="24" font-weight="bold" fill="#14532d">8</text>
  <text x="720" y="346" text-anchor="middle" font-size="14" fill="#334155">Analogi: Blender — masukkan buah (input), hasilkan jus (output)</text>
</svg>"""),
        "ai_logika_alur.png": (960, 380, """
<svg viewBox="0 0 960 380" width="960" height="380" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, Arial, sans-serif">
  <rect width="960" height="380" fill="#ffffff"/>
  <line x1="480" y1="24" x2="480" y2="356" stroke="#e2e8f0" stroke-width="2"/>
  <text x="240" y="42" text-anchor="middle" font-size="21" font-weight="bold" fill="#0f3a60">PERCABANGAN (if / else)</text>
  <text x="240" y="64" text-anchor="middle" font-size="14" fill="#475569">Memilih satu jalur berdasarkan syarat benar atau salah</text>

  <rect x="155" y="92" width="170" height="54" rx="27" fill="#e0f2fe" stroke="#02569b" stroke-width="2"/>
  <text x="240" y="125" text-anchor="middle" font-size="16" font-weight="bold" fill="#0c4a6e">nilai &gt;= 75 ?</text>

  <path d="M190 146 L128 214" stroke="#16a34a" stroke-width="3" fill="none"/>
  <path d="M290 146 L352 214" stroke="#d97706" stroke-width="3" fill="none"/>

  <rect x="44" y="216" width="168" height="72" rx="12" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="128" y="246" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Benar (if)</text>
  <text x="128" y="270" text-anchor="middle" font-size="14" fill="#14532d">Cetak "Lulus"</text>

  <rect x="268" y="216" width="168" height="72" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="352" y="246" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Salah (else)</text>
  <text x="352" y="270" text-anchor="middle" font-size="14" fill="#78350f">Cetak "Latihan Lagi"</text>
  <text x="240" y="336" text-anchor="middle" font-size="14" fill="#334155">Analogi: Papan penunjuk persimpangan jalan</text>

  <text x="720" y="42" text-anchor="middle" font-size="21" font-weight="bold" fill="#0f3a60">PERULANGAN (Loop for)</text>
  <text x="720" y="64" text-anchor="middle" font-size="14" fill="#475569">Mengulang tugas berpola otomatis tanpa mengetik ulang</text>

  <rect x="524" y="132" width="108" height="76" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
  <text x="578" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#1d4ed8">Putaran 1</text>
  <text x="578" y="188" text-anchor="middle" font-size="13" fill="#334155">Halo ke-1</text>

  <line x1="632" y1="170" x2="660" y2="170" stroke="#02569b" stroke-width="2.5"/>
  <polygon points="658,164 668,170 658,176" fill="#02569b"/>

  <rect x="668" y="132" width="108" height="76" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
  <text x="722" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#1d4ed8">Putaran 2</text>
  <text x="722" y="188" text-anchor="middle" font-size="13" fill="#334155">Halo ke-2</text>

  <line x1="776" y1="170" x2="804" y2="170" stroke="#02569b" stroke-width="2.5"/>
  <polygon points="802,164 812,170 802,176" fill="#02569b"/>

  <rect x="812" y="132" width="108" height="76" rx="12" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
  <text x="866" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#1d4ed8">Putaran 3</text>
  <text x="866" y="188" text-anchor="middle" font-size="13" fill="#334155">Halo ke-3</text>

  <path d="M866 220 C866 266, 578 266, 578 220" stroke="#0f766e" stroke-width="2.5" stroke-dasharray="6,4" fill="none"/>
  <polygon points="572,226 578,214 584,226" fill="#0f766e"/>
  <text x="720" y="276" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f766e">Otomatis berhenti saat syarat selesai (i &lt;= 3)</text>
  <text x="720" y="336" text-anchor="middle" font-size="14" fill="#334155">Analogi: Sabuk mesin stempel otomatis bertingkat</text>
</svg>"""),
        "ai_widget_tree_keluarga.png": (960, 410, """
<svg viewBox="0 0 960 410" width="960" height="410" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, Arial, sans-serif">
  <rect width="960" height="410" fill="#ffffff"/>
  <text x="330" y="40" text-anchor="middle" font-size="22" font-weight="bold" fill="#0f3a60">POHON WIDGET (WIDGET TREE)</text>
  <rect x="210" y="64" width="240" height="58" rx="12" fill="#02569b"/>
  <text x="330" y="92" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Scaffold</text>
  <text x="330" y="112" text-anchor="middle" font-size="13" fill="#bae6fd">Rangka Satu Layar Penuh</text>

  <path d="M270 122 L160 178" stroke="#64748b" stroke-width="2.5" fill="none"/>
  <path d="M390 122 L470 178" stroke="#64748b" stroke-width="2.5" fill="none"/>

  <rect x="64" y="180" width="190" height="58" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="159" y="207" text-anchor="middle" font-size="17" font-weight="bold" fill="#0c4a6e">AppBar</text>
  <text x="159" y="227" text-anchor="middle" font-size="13" fill="#334155">Bilah Judul Atas</text>

  <rect x="366" y="180" width="208" height="58" rx="12" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="470" y="207" text-anchor="middle" font-size="17" font-weight="bold" fill="#14532d">Column</text>
  <text x="470" y="227" text-anchor="middle" font-size="13" fill="#166534">Rak Tersusun ke Bawah</text>

  <path d="M420 238 L345 294" stroke="#64748b" stroke-width="2.5" fill="none"/>
  <path d="M520 238 L585 294" stroke="#64748b" stroke-width="2.5" fill="none"/>

  <rect x="255" y="296" width="160" height="56" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>
  <text x="335" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f172a">Text</text>
  <text x="335" y="341" text-anchor="middle" font-size="12.5" fill="#475569">Tulisan Sapaan</text>

  <rect x="495" y="296" width="180" height="56" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="585" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#92400e">ElevatedButton</text>
  <text x="585" y="341" text-anchor="middle" font-size="12.5" fill="#78350f">Tombol Klik</text>

  <!-- Right matching mini phone -->
  <rect x="730" y="54" width="180" height="306" rx="22" fill="#f8fafc" stroke="#475569" stroke-width="3"/>
  <rect x="742" y="74" width="156" height="44" rx="6" fill="#02569b"/>
  <text x="820" y="102" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">AppBar Judul</text>
  <rect x="756" y="148" width="128" height="36" rx="6" fill="#e2e8f0"/>
  <text x="820" y="171" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f172a">Halo Dunia</text>
  <rect x="762" y="206" width="116" height="38" rx="19" fill="#02569b"/>
  <text x="820" y="230" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">Mulai</text>
  <text x="820" y="384" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f3a60">Wujud di Layar HP</text>
</svg>"""),
        "ai_api_kurir_json.png": (960, 380, """
<svg viewBox="0 0 960 380" width="960" height="380" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, Arial, sans-serif">
  <rect width="960" height="380" fill="#ffffff"/>
  <text x="480" y="38" text-anchor="middle" font-size="22" font-weight="bold" fill="#0f3a60">ANALOGI REST API &amp; JSON (Pelayan &amp; Kotak Paket)</text>

  <rect x="44" y="96" width="210" height="190" rx="18" fill="#eff6ff" stroke="#02569b" stroke-width="2"/>
  <text x="149" y="138" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f3a60">Aplikasi Flutter</text>
  <text x="149" y="164" text-anchor="middle" font-size="13.5" fill="#334155">(Pemesan Makanan)</text>
  <rect x="72" y="190" width="154" height="58" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
  <text x="149" y="216" text-anchor="middle" font-size="13" fill="#1d4ed8">http.get(url)</text>
  <text x="149" y="236" text-anchor="middle" font-size="12" fill="#475569">"Minta data cuaca"</text>

  <line x1="262" y1="145" x2="365" y2="145" stroke="#02569b" stroke-width="3"/>
  <polygon points="363,138 377,145 363,152" fill="#02569b"/>
  <text x="316" y="132" text-anchor="middle" font-size="13" font-weight="bold" fill="#02569b">1. Request</text>

  <rect x="380" y="102" width="200" height="178" rx="18" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="480" y="138" text-anchor="middle" font-size="18" font-weight="bold" fill="#92400e">Paket Data JSON</text>
  <text x="480" y="162" text-anchor="middle" font-size="13" fill="#78350f">(Kurir Membawa Kardus)</text>
  <rect x="400" y="182" width="160" height="72" rx="8" fill="#ffffff" stroke="#fcd34d" stroke-width="1.5"/>
  <text x="480" y="206" text-anchor="middle" font-size="13" font-family="Liberation Mono, monospace" fill="#b82020">{"kota": "Surabaya",</text>
  <text x="480" y="226" text-anchor="middle" font-size="13" font-family="Liberation Mono, monospace" fill="#0451a5"> "suhu": 31}</text>

  <line x1="588" y1="145" x2="690" y2="145" stroke="#02569b" stroke-width="3"/>
  <polygon points="688,138 702,145 688,152" fill="#02569b"/>
  <text x="642" y="132" text-anchor="middle" font-size="13" font-weight="bold" fill="#02569b">2. Ambil</text>

  <line x1="702" y1="238" x2="594" y2="238" stroke="#16a34a" stroke-width="3"/>
  <polygon points="596,231 582,238 596,245" fill="#16a34a"/>
  <text x="642" y="260" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">3. Response</text>

  <line x1="376" y1="238" x2="268" y2="238" stroke="#16a34a" stroke-width="3"/>
  <polygon points="270,231 256,238 270,245" fill="#16a34a"/>
  <text x="316" y="260" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">4. Tampil UI</text>

  <rect x="706" y="96" width="210" height="190" rx="18" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
  <text x="811" y="138" text-anchor="middle" font-size="18" font-weight="bold" fill="#14532d">Server / Database</text>
  <text x="811" y="164" text-anchor="middle" font-size="13.5" fill="#166534">(Dapur Gudang Data)</text>
  <rect x="734" y="190" width="154" height="58" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="811" y="216" text-anchor="middle" font-size="13" fill="#15803d">Menyiapkan data</text>
  <text x="811" y="236" text-anchor="middle" font-size="12" fill="#334155">dengan Future async</text>

  <text x="480" y="346" text-anchor="middle" font-size="14" fill="#334155">FutureBuilder menampilkan indikator berputar saat menunggu, lalu melukis data saat paket tiba.</text>
</svg>"""),
    }
    for fname, (w, h, svg) in specs.items():
        out = os.path.join(ILLUS_DIR, fname)
        if not os.path.exists(out):
            _chrome_svg_png(svg, out, w, h)
            print("Generated analogy illustration:", out)


if __name__ == "__main__":
    generate_real_flutter_screenshots()
    generate_beginner_vector_analogies()
