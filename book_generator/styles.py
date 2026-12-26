# -*- coding: utf-8 -*-
"""
Modul Gaya CSS Standar Cetak Buku A5 (Persis template.pdf)
"""

BOOK_CSS = """
  /* ==============================================================
     PENGATURAN TATA LETAK CETAK STANDAR A5 (PERSIS TEMPLATE.PDF)
     Ukuran fisik halaman: 148mm x 210mm (419.55pt x 595.3pt)
     Batas Margin: Kiri 36pt, Kanan 36pt, Atas 36pt, Bawah 48pt
     ============================================================== */
  @page {
    size: 148mm 210mm;
    margin: 36pt 36pt 48pt 36pt; /* Margin bawah 48pt agar footer memiliki ruang bernapas aman */
  }
  
  /* Halaman Pertama (Cover Penuh Tanpa Margin & Footer) */
  @page:first {
    margin: 0;
    @bottom-left { content: none; }
    @bottom-right { content: none; }
  }

  /* Halaman Kiri (Genap) - Running Header & Footer Berjarak Aman */
  @page:left {
    @bottom-left {
      content: "BELAJAR FLUTTER DARI NOL";
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
    @bottom-right {
      content: counter(page);
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
  }

  /* Halaman Kanan (Ganjil) - Running Header & Footer Berjarak Aman */
  @page:right {
    @bottom-left {
      content: counter(page);
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
    @bottom-right {
      content: "BELAJAR FLUTTER DARI NOL";
      font-family: "Liberation Serif", "Times New Roman", Times, serif;
      font-size: 8.5pt;
      color: #000000;
      vertical-align: top;
      padding-top: 8pt;
    }
  }

  /* Tipografi Global Standar Penerbitan */
  body {
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    font-size: 9.8pt;
    line-height: 1.28;
    color: #000000;
    margin: 0;
    padding: 0;
    background: #FFFFFF;
  }

  /* Paragraf Standar: Justify Rata Kanan-Kiri & Indentasi Baris Pertama 20pt */
  p {
    text-align: justify;
    text-justify: inter-word;
    text-indent: 20pt;
    margin: 0 0 5pt 0;
  }

  p.no-indent {
    text-indent: 0 !important;
  }

  /* ==============================================================
     ATURAN PENOMORAN SEJAJAR (DILARANG TABULASI PADA NOMOR)
     ============================================================== */
  ol, ul {
    margin: 3pt 0 6pt 0;
    padding-left: 18pt;
    list-style-position: outside;
  }
  ol li, ul li {
    text-indent: 0 !important; /* Dilarang ada tabulasi baris pertama */
    text-align: justify;
    margin-bottom: 3pt;
    line-height: 1.28;
    padding-left: 2pt;
  }
  p.num-item {
    text-indent: 0 !important;
    display: flex;
    align-items: flex-start;
    margin: 0 0 3pt 0;
    text-align: justify;
    line-height: 1.28;
  }
  p.num-item .n-badge {
    display: inline-block;
    width: 18pt;
    flex-shrink: 0;
    font-weight: bold;
    text-align: left;
  }

  /* Pemutus Halaman */
  .page-break {
    page-break-after: always;
    break-after: page;
  }

  /* Cover Penuh (Halaman 1) */
  .cover-page {
    width: 148mm;
    height: 210mm;
    page-break-after: always;
    break-after: page;
    margin: 0;
    padding: 0;
  }
  .cover-image {
    width: 148mm;
    height: 210mm;
    object-fit: fill;
    display: block;
  }

  /* Halaman Judul & Metadata (Halaman 2) RATA TENGAH SEMPURNA */
  .title-page {
    page-break-after: always;
    break-after: page;
    text-align: center !important;
    padding-top: 35pt;
    height: 440pt;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    box-sizing: border-box;
  }
  .title-page div {
    width: 100%;
    text-align: center !important;
  }
  .title-page h1 {
    font-size: 16pt;
    font-weight: bold;
    margin: 0 0 6pt 0;
    letter-spacing: 0.5px;
    text-align: center !important;
    text-indent: 0 !important;
    width: 100%;
  }
  .title-page .subtitle {
    font-size: 10pt;
    font-style: italic;
    margin: 0;
    color: #333333;
    text-indent: 0 !important;
    text-align: center !important;
    width: 100%;
  }
  .title-page .edition {
    font-size: 9.5pt;
    font-weight: bold;
    margin: 0;
    text-indent: 0 !important;
    text-align: center !important;
    line-height: 1.5;
    width: 100%;
  }
  .title-page .credits {
    text-align: center !important;
    font-size: 9pt;
    line-height: 1.8;
    margin: 0;
    width: 100%;
  }
  .title-page .credits p,
  .title-page p {
    text-indent: 0 !important;
    text-align: center !important;
    margin: 0 0 2pt 0;
    width: 100%;
  }

  /* Halaman Hak Cipta (Halaman 3) */
  .copyright-page {
    page-break-after: always;
    break-after: page;
    padding-top: 10mm;
    font-size: 8.8pt;
    line-height: 1.45;
  }
  .copyright-page h2 {
    text-align: center;
    font-size: 10.5pt;
    font-weight: bold;
    margin-bottom: 14pt;
  }
  .copyright-page p {
    text-indent: 0;
    margin-bottom: 6pt;
  }
  .copyright-page ol {
    margin: 0 0 8pt 14pt;
    padding: 0;
  }
  .copyright-page li {
    text-align: justify;
    margin-bottom: 6pt;
    text-indent: 0 !important;
  }

  /* Halaman Kata Pengantar (Halaman 4) */
  .preface-page {
    page-break-after: always;
    break-after: page;
    padding-top: 0;
    font-size: 9.5pt;
  }
  .preface-page h2 {
    text-align: center;
    font-size: 11pt;
    font-weight: bold;
    margin-bottom: 10pt;
  }
  .preface-page p {
    margin-bottom: 5pt;
    line-height: 1.35;
  }

  /* ==============================================================
     HALAMAN DAFTAR ISI INTERAKTIF (BISA DIKLIK MENUJU HALAMAN)
     ============================================================== */
  .toc-page {
    page-break-after: always;
    break-after: page;
    padding-top: 0;
  }
  .toc-page h2 {
    text-align: center;
    font-size: 11.5pt;
    font-weight: bold;
    margin-bottom: 4pt;
  }
  .toc-subtitle {
    text-align: center;
    font-style: italic;
    font-size: 9.5pt;
    margin-bottom: 12pt;
    text-indent: 0;
  }
  .toc-part-title {
    font-weight: bold;
    font-size: 9.8pt;
    color: #02569B;
    margin-top: 8pt;
    margin-bottom: 2pt;
    text-indent: 0;
    border-bottom: 1px solid #CBD5E1;
    padding-bottom: 2pt;
  }
  .toc-list {
    font-size: 8.8pt;
    line-height: 1.45;
  }
  .toc-link {
    text-decoration: none;
    color: #000000;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 2pt;
  }
  .toc-link:hover {
    color: #02569B;
  }
  .toc-chapter {
    font-weight: bold;
    margin-top: 5pt;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    text-decoration: none;
    color: #000000;
    page-break-after: avoid;
    break-after: avoid;
  }
  .toc-chapter:hover {
    color: #02569B;
  }
  .toc-sub {
    padding-left: 12pt;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    text-decoration: none;
    color: #000000;
  }
  .toc-sub:hover {
    color: #02569B;
  }
  .toc-dots {
    flex: 1;
    border-bottom: 1px dotted #666666;
    margin: 0 4pt 3pt 4pt;
  }

  /* ==============================================================
     HEADER BAB (PERSIS TEMPLATE.PDF)
     Wadah Badge Alami (Lebar 68pt, Tinggi 54pt)
     ============================================================== */
  .chapter-header {
    page-break-before: always;
    break-before: page;
    display: flex;
    align-items: center;
    margin-top: 0 !important;
    padding-top: 0 !important;
    margin-bottom: 20pt;
  }
  .chapter-badge-container {
    position: relative;
    width: 68pt;
    height: 54pt;
    flex-shrink: 0;
    margin-right: 14pt;
  }
  .chapter-badge-img {
    width: 68pt;
    height: 54pt;
    display: block;
  }
  .chapter-badge-text {
    position: absolute;
    top: 48%;
    left: 54%;
    transform: translate(-50%, -50%);
    font-size: 13pt;
    font-weight: bold;
    color: #000000;
    white-space: nowrap;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    letter-spacing: 0.5px;
  }
  .chapter-title-text {
    font-size: 13.5pt;
    font-weight: bold;
    line-height: 1.22;
    color: #000000;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
  }

  /* Subbab */
  h3.subbab {
    font-size: 10.5pt;
    font-weight: bold;
    margin: 10pt 0 3pt 0;
    text-indent: 0;
    page-break-after: avoid;
    break-after: avoid;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
  }

  /* ==============================================================
     ILUSTRASI GAMBAR & CAPTION (PERSIS TEMPLATE.PDF)
     ============================================================== */
  .book-figure {
    margin: 8pt auto 8pt auto;
    text-align: center;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .book-figure img {
    max-width: 290pt;
    max-height: 125pt;
    height: auto;
    border-radius: 3px;
    display: block;
    margin: 0 auto;
    box-shadow: none !important;
    border: none !important;
  }
  .book-caption {
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    font-size: 8.8pt;
    font-style: italic;
    color: #000000;
    text-align: center;
    margin-top: 4pt;
    margin-bottom: 6pt;
    line-height: 1.25;
    padding: 0 10pt;
    text-indent: 0;
  }

  /* ==============================================================
     BLOK KODE PROGRAM GAYA VS CODE LIGHT THEME DENGAN GARIS PANDU
     ============================================================== */
  pre.code-block {
    background: #F8FAFC !important;
    border: 1px solid #E2E8F0 !important;
    border-left: 3pt solid #02569B !important;
    border-radius: 4px !important;
    padding: 6pt 8pt;
    font-family: "Ubuntu Mono", "Liberation Mono", Consolas, monospace;
    font-size: 8.2pt;
    line-height: 1.28;
    color: #1E293B;
    overflow-x: auto;
    margin: 5pt 0 6pt 0;
    white-space: pre-wrap;
    page-break-inside: auto !important;
    break-inside: auto !important;
  }
  code {
    font-family: "Ubuntu Mono", "Liberation Mono", Consolas, monospace;
    font-size: 8.4pt;
    background: #F1F5F9;
    padding: 1pt 3pt;
    border-radius: 3px;
    color: #02569B;
  }
  pre.code-block code {
    background: transparent;
    padding: 0;
    color: inherit;
    font-size: inherit;
  }
  /* Pewarnaan Sintaks VS Code Light Theme */
  .code-block .kwd { color: #0000FF; font-weight: bold; } /* Keywords: void, class, return, const, final, super */
  .code-block .cls { color: #267F99; font-weight: 600; }  /* Classes / Widgets: StatelessWidget, Scaffold, Container */
  .code-block .str { color: #A31515; }                   /* Strings: 'Halo', "assets/..." */
  .code-block .num { color: #098658; }                   /* Numbers: 12, 45.0 */
  .code-block .ann { color: #795E26; font-weight: 600; }  /* Annotations: @override */
  .code-block .com { color: #008000; font-style: italic; }/* Comments: // komentar */
  .code-block .prop { color: #001080; }                  /* Properties: child:, body:, padding: */
  .code-block .guide { color: #94A3B8; font-weight: normal; user-select: none; } /* Pemandu Vertikal Dashed ┆ */

  /* ==============================================================
     HEADER LAMPIRAN (RATA TENGAH TANPA KOTAK BADGE)
     ============================================================== */
  .appendix-header {
    page-break-before: always;
    break-before: page;
    text-align: center !important;
    margin-top: 0 !important;
    padding-top: 20pt !important;
    margin-bottom: 18pt !important;
    display: block !important;
  }
  .appendix-title {
    font-size: 13.5pt;
    font-weight: bold;
    color: #000000;
    margin: 0 0 4pt 0;
    text-align: center !important;
    font-family: "Liberation Serif", "Times New Roman", Times, serif;
    letter-spacing: 0.3px;
    text-indent: 0 !important;
  }
  .appendix-subtitle {
    font-size: 10pt;
    font-style: italic;
    color: #475569;
    text-align: center !important;
    text-indent: 0 !important;
    margin: 0;
  }

  /* Ringkasan & Latihan Mandiri */
  .section-summary-title {
    font-size: 10.2pt;
    font-weight: bold;
    margin-top: 8pt;
    margin-bottom: 2pt;
    text-indent: 0;
    page-break-after: avoid;
  }
  .exercise-list {
    margin: 2pt 0 6pt 14pt;
    padding: 0;
    font-size: 9.3pt;
    line-height: 1.32;
  }
  .exercise-list li {
    margin-bottom: 2pt;
    text-align: justify;
    text-indent: 0 !important;
  }

  /* Kotak Catatan / Highlight Definisi & Kegunaan */
  .info-box {
    border-left: 2.5pt solid #02569B;
    background: #F8FAFC;
    padding: 5pt 9pt;
    margin: 6pt 0;
    font-size: 9pt;
    line-height: 1.28;
    page-break-inside: avoid;
  }
  .info-box p {
    text-indent: 0;
    margin-bottom: 2pt;
  }

  /* Tabel Rapi untuk Cheat Sheet / Matrix */
  table.book-table {
    width: 100%;
    border-collapse: collapse;
    margin: 6pt 0 8pt 0;
    font-size: 8.6pt;
    line-height: 1.25;
    page-break-inside: avoid;
  }
  table.book-table th, table.book-table td {
    border: 1px solid #CBD5E1;
    padding: 4pt 6pt;
    text-align: left;
    vertical-align: top;
  }
  table.book-table th {
    background-color: #F1F5F9;
    font-weight: bold;
  }
"""

