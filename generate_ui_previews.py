#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import subprocess
import tempfile

WORKSPACE = "/home/dev-alvin/PROJECTS/MOBILE/buku flutter"
ASSETS_DIR = os.path.join(WORKSPACE, "assets/images")
os.makedirs(ASSETS_DIR, exist_ok=True)

CHROME = "/usr/bin/google-chrome"

def render_html_to_png(html_content, output_path, width=420, height=280):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html_content)
        tmp_html = f.name
    
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--window-size={width},{height}",
        "--hide-scrollbars",
        f"--screenshot={output_path}",
        tmp_html
    ]
    subprocess.run(cmd, check=True)
    os.remove(tmp_html)
    print(f"Generated: {output_path}")

# 1. Kartu Identitas Magang
html_kartu_magang = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {
    margin: 0;
    padding: 16px;
    background: #F1F5F9;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .card {
    width: 360px;
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
    overflow: hidden;
  }
  .header-bar {
    background: linear-gradient(135deg, #02569B 0%, #0175C2 100%);
    padding: 14px 16px;
    display: flex;
    align-items: center;
    color: white;
  }
  .avatar {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: #FFFFFF;
    color: #02569B;
    font-weight: bold;
    font-size: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 12px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.15);
  }
  .header-info h2 {
    margin: 0;
    font-size: 15px;
    font-weight: 700;
  }
  .header-info p {
    margin: 2px 0 0 0;
    font-size: 11px;
    opacity: 0.9;
  }
  .body-content {
    padding: 14px 16px;
  }
  .badge-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10px;
  }
  .role-badge {
    background: #E0F2FE;
    color: #0369A1;
    font-size: 10.5px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 12px;
    letter-spacing: 0.3px;
  }
  .status-badge {
    display: flex;
    align-items: center;
    font-size: 11px;
    font-weight: 600;
    color: #16A34A;
  }
  .dot {
    width: 7px;
    height: 7px;
    background: #16A34A;
    border-radius: 50%;
    margin-right: 5px;
  }
  .info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    background: #F8FAFC;
    padding: 10px;
    border-radius: 8px;
    font-size: 11px;
    border: 1px solid #F1F5F9;
  }
  .info-item span {
    display: block;
    color: #64748B;
    font-size: 9.5px;
    margin-bottom: 1px;
  }
  .info-item strong {
    color: #0F172A;
  }
</style>
</head>
<body>
  <div class="card">
    <div class="header-bar">
      <div class="avatar">AF</div>
      <div class="header-info">
        <h2>Alfiansyah</h2>
        <p>Mobile Frontend Engineer Intern</p>
      </div>
    </div>
    <div class="body-content">
      <div class="badge-row">
        <span class="role-badge">DIVISI TEKNIK MOBILE</span>
        <span class="status-badge"><span class="dot"></span>STATUS: AKTIF</span>
      </div>
      <div class="info-grid">
        <div class="info-item">
          <span>NOMOR INDUK MAGANG</span>
          <strong>INT-2026-FLT01</strong>
        </div>
        <div class="info-item">
          <span>PEMBIMBING LAPANGAN</span>
          <strong>Lead Mobile Engineer</strong>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""

# 2. Kartu Profil Profesional
html_kartu_profil = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {
    margin: 0;
    padding: 16px;
    background: #F1F5F9;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .card {
    width: 360px;
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
    padding: 16px;
    box-sizing: border-box;
  }
  .top-row {
    display: flex;
    align-items: center;
    margin-bottom: 12px;
  }
  .avatar-lg {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: linear-gradient(135deg, #02569B 0%, #0175C2 100%);
    color: white;
    font-weight: bold;
    font-size: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 12px;
    box-shadow: 0 3px 8px rgba(2,86,155,0.3);
  }
  .top-info h3 {
    margin: 0;
    font-size: 15px;
    color: #0F172A;
  }
  .top-info p {
    margin: 2px 0 0 0;
    font-size: 11.5px;
    color: #64748B;
  }
  .bio-text {
    font-size: 11px;
    color: #334155;
    line-height: 1.4;
    margin: 0 0 12px 0;
  }
  .stats-row {
    display: flex;
    justify-content: space-around;
    background: #F8FAFC;
    border-radius: 8px;
    padding: 8px 0;
    margin-bottom: 12px;
    border: 1px solid #F1F5F9;
  }
  .stat-col {
    text-align: center;
  }
  .stat-col .val {
    font-weight: 700;
    font-size: 13px;
    color: #02569B;
  }
  .stat-col .lbl {
    font-size: 9.5px;
    color: #64748B;
    margin-top: 1px;
  }
  .btn-row {
    display: flex;
    gap: 8px;
  }
  .btn-primary {
    flex: 1;
    background: #02569B;
    color: white;
    text-align: center;
    padding: 7px 0;
    border-radius: 6px;
    font-size: 11px;
    font-weight: 600;
  }
  .btn-secondary {
    flex: 1;
    background: #F1F5F9;
    color: #334155;
    text-align: center;
    padding: 7px 0;
    border-radius: 6px;
    font-size: 11px;
    font-weight: 600;
    border: 1px solid #CBD5E1;
  }
</style>
</head>
<body>
  <div class="card">
    <div class="top-row">
      <div class="avatar-lg">AF</div>
      <div class="top-info">
        <h3>Alfiansyah</h3>
        <p>Flutter Developer & Layout Enthusiast</p>
      </div>
    </div>
    <p class="bio-text">
      Membangun aplikasi mobile berkualitas tinggi dengan arsitektur bersih dan render 120 FPS di Android & iOS.
    </p>
    <div class="stats-row">
      <div class="stat-col">
        <div class="val">18</div>
        <div class="lbl">Proyek</div>
      </div>
      <div class="stat-col">
        <div class="val">4.9 ★</div>
        <div class="lbl">Rating</div>
      </div>
      <div class="stat-col">
        <div class="val">100%</div>
        <div class="lbl">Penyelesaian</div>
      </div>
    </div>
    <div class="btn-row">
      <div class="btn-primary">Hubungi Mentor</div>
      <div class="btn-secondary">Lihat Portofolio</div>
    </div>
  </div>
</body>
</html>
"""

# 3. Aplikasi To-Do List Interaktif
html_todo_app = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {
    margin: 0;
    padding: 16px;
    background: #F1F5F9;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .phone-screen {
    width: 360px;
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #CBD5E1;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
    overflow: hidden;
    position: relative;
    padding-bottom: 24px;
  }
  .app-bar {
    background: #02569B;
    color: white;
    padding: 12px 16px;
    font-size: 14px;
    font-weight: 600;
    display: flex;
    align-items: center;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  }
  .todo-list {
    padding: 8px 12px;
  }
  .todo-item {
    display: flex;
    align-items: center;
    padding: 9px 8px;
    border-bottom: 1px solid #F1F5F9;
    font-size: 11.5px;
  }
  .check-box {
    width: 17px;
    height: 17px;
    border-radius: 4px;
    margin-right: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    flex-shrink: 0;
  }
  .check-box.done {
    background: #02569B;
    color: white;
  }
  .check-box.pending {
    border: 1.5px solid #94A3B8;
  }
  .text.done {
    text-decoration: line-through;
    color: #94A3B8;
  }
  .text.pending {
    color: #1E293B;
    font-weight: 500;
  }
  .fab {
    position: absolute;
    bottom: 14px;
    right: 14px;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: #02569B;
    color: white;
    font-size: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 10px rgba(2,86,155,0.4);
    font-weight: 300;
  }
</style>
</head>
<body>
  <div class="phone-screen">
    <div class="app-bar">Daftar Tugas Harian</div>
    <div class="todo-list">
      <div class="todo-item">
        <div class="check-box done">✓</div>
        <div class="text done">Instalasi Flutter SDK & flutter doctor</div>
      </div>
      <div class="todo-item">
        <div class="check-box done">✓</div>
        <div class="text done">Konfigurasi VS Code & Bracket Pair Guides</div>
      </div>
      <div class="todo-item">
        <div class="check-box pending"></div>
        <div class="text pending">Kuasai Siklus Hidup StatefulWidget</div>
      </div>
      <div class="todo-item">
        <div class="check-box pending"></div>
        <div class="text pending">Implementasi Validasi Real-Time Form</div>
      </div>
    </div>
    <div class="fab">+</div>
  </div>
</body>
</html>
"""

# 4. Formulir Validasi Input
html_form_val = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {
    margin: 0;
    padding: 16px;
    background: #F1F5F9;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .form-card {
    width: 360px;
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #CBD5E1;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
    padding: 16px;
    box-sizing: border-box;
  }
  .form-title {
    font-size: 14px;
    font-weight: 700;
    color: #0F172A;
    margin: 0 0 12px 0;
  }
  .field-group {
    margin-bottom: 10px;
  }
  .field-label {
    display: block;
    font-size: 10.5px;
    font-weight: 600;
    color: #475569;
    margin-bottom: 3px;
  }
  .input-box {
    width: 100%;
    padding: 7px 10px;
    font-size: 11.5px;
    border-radius: 6px;
    border: 1px solid #CBD5E1;
    box-sizing: border-box;
    outline: none;
    background: #FAFAFA;
  }
  .input-box.error {
    border-color: #DC2626;
    background: #FEF2F2;
  }
  .error-text {
    font-size: 9.5px;
    color: #DC2626;
    margin-top: 3px;
    display: flex;
    align-items: center;
  }
  .btn-submit {
    width: 100%;
    background: #02569B;
    color: white;
    text-align: center;
    padding: 8px 0;
    border-radius: 6px;
    font-size: 11.5px;
    font-weight: 600;
    margin-top: 10px;
  }
</style>
</head>
<body>
  <div class="form-card">
    <div class="form-title">Pendaftaran Akun Baru</div>
    <div class="field-group">
      <span class="field-label">Nama Lengkap</span>
      <input class="input-box" value="Alfiansyah" readonly>
    </div>
    <div class="field-group">
      <span class="field-label">Alamat Email</span>
      <input class="input-box error" value="alfian.dev" readonly>
      <div class="error-text">⚠ Format email tidak valid (harus mengandung @ dan .)</div>
    </div>
    <div class="field-group">
      <span class="field-label">Nomor Telepon</span>
      <input class="input-box" value="0812-3456-7890" readonly>
    </div>
    <div class="btn-submit">Kirim Pendaftaran</div>
  </div>
</body>
</html>
"""

render_html_to_png(html_kartu_magang, os.path.join(ASSETS_DIR, "preview_kartu_magang.png"), 420, 240)
render_html_to_png(html_kartu_profil, os.path.join(ASSETS_DIR, "preview_kartu_profil.png"), 420, 275)
render_html_to_png(html_todo_app, os.path.join(ASSETS_DIR, "preview_todo_app.png"), 420, 255)
render_html_to_png(html_form_val, os.path.join(ASSETS_DIR, "preview_form_validation.png"), 420, 280)
print("All previews generated successfully!")

