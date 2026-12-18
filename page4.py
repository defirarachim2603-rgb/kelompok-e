#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17 16:57
# Distributed under terms of the MIT license.

import streamlit as st
from pathlib import Path
from PIL import Image

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Profil Tim | Pelacak Resesi AS",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - DESAIN MODERN (SENADA DENGAN PAGE 1-3)
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #f4f8ff, #f9f7ff, #ffffff);
    color: #172554;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eaf2ff, #f5f0ff);
}

[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background:
    radial-gradient(circle at 85% 20%, rgba(139,92,246,.5), transparent 32%),
    linear-gradient(120deg, #102c70 0%, #2563eb 55%, #7161d9 100%);
    border-radius: 28px;
    padding: 42px 45px;
    color: white;
    box-shadow: 0 18px 45px rgba(37,99,235,.20);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "TIM";
    position: absolute;
    right: 28px;
    bottom: -52px;
    font-family: Manrope;
    font-weight: 800;
    font-size: 165px;
    color: rgba(255,255,255,.07);
}

.hero-label {
    color: #bfdbfe;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 800;
}

.hero h1 {
    font-family: Manrope;
    font-size: clamp(30px, 3.8vw, 48px);
    line-height: 1.14;
    font-weight: 800;
    color: white;
    margin-top: 14px;
    margin-bottom: 12px;
    max-width: 780px;
}

.hero p {
    font-size: 16px;
    line-height: 1.75;
    color: #e0ecff;
    max-width: 760px;
}

.hero-pill {
    display: inline-block;
    padding: 8px 15px;
    margin: 12px 6px 0 0;
    border-radius: 30px;
    background: rgba(255,255,255,.14);
    border: 1px solid rgba(255,255,255,.26);
    color: white;
    font-size: 12px;
    font-weight: 600;
}

.section-label {
    color: #2563eb;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.section-title {
    color: #172554;
    font-family: Manrope;
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 5px;
}

.section-description {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 18px;
}

.info-card {
    background: white;
    border-radius: 22px;
    padding: 24px 26px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.06);
    height: 100%;
    border-top: 4px solid #2563eb;
}

.info-card.purple { border-top-color: #7c3aed; }
.info-card.cyan   { border-top-color: #0891b2; }

.info-card h3 {
    color: #172554;
    font-family: Manrope;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 8px;
}

.info-card p {
    color: #475569;
    font-size: 14px;
    line-height: 1.75;
    margin: 0;
}

.member-card {
    background: white;
    border-radius: 20px;
    padding: 22px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.05);
    text-align: center;
    height: 100%;
    border-bottom: 4px solid #2563eb;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.member-card.purple { border-bottom-color: #7c3aed; }
.member-card.cyan   { border-bottom-color: #0891b2; }
.member-card.green  { border-bottom-color: #16a34a; }

.member-avatar {
    width: 62px;
    height: 62px;
    border-radius: 50%;
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    font-size: 24px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 12px auto;
}

.member-name {
    font-family: Manrope;
    font-size: 17px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 4px;
}

.member-role {
    display: inline-block;
    background: #eff6ff;
    color: #2563eb;
    font-size: 11px;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 20px;
    margin-bottom: 10px;
}

.member-desc {
    color: #64748b;
    font-size: 13px;
    line-height: 1.6;
    margin-bottom: 16px;
}

.ig-btn {
    display: inline-block;
    text-decoration: none !important;
    background: linear-gradient(120deg, #2563eb, #7c3aed);
    color: #ffffff !important;
    font-size: 12.5px;
    font-weight: 700;
    padding: 9px 16px;
    border-radius: 999px;
    box-shadow: 0 6px 14px rgba(37, 99, 235, 0.22);
    transition: transform 0.15s ease, opacity 0.15s ease;
}

.ig-btn:hover {
    transform: translateY(-2px);
    opacity: 0.94;
}

.why-box {
    background: linear-gradient(110deg, #e8f2ff, #f0eaff);
    border: 1px solid #dce8ff;
    padding: 26px 28px;
    border-radius: 22px;
    margin-top: 8px;
}

.why-box h3 {
    color: #172554;
    font-family: Manrope;
    font-weight: 800;
    margin-bottom: 10px;
}

.why-box p {
    color: #475569;
    font-size: 14.5px;
    line-height: 1.8;
}

.tech-pill {
    display: inline-block;
    background: white;
    border: 1px solid #cbd5e1;
    color: #1e293b;
    padding: 8px 16px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 700;
    margin: 6px 6px 0 0;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
}

.photo-frame {
    background: white;
    padding: 12px;
    border-radius: 22px;
    border: 1px solid #e5edfa;
    box-shadow: 0 12px 30px rgba(30,64,175,.10);
}

.footer {
    text-align: center;
    padding: 30px;
    color: #94a3b8;
    font-size: 11px;
    line-height: 1.8;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. SIDEBAR
# ============================================================

st.sidebar.markdown("""
# 📊 KONDISI EKONOMI

### Profil Kelompok E

Kenalan sama tim di balik **Pelacak Resesi AS**, tujuan pembuatan web ini, dan Instagram tiap anggota.

---
""")

st.sidebar.info("📧 Kontak:\nanung@trisakti.ac.id")

# ============================================================
# 4. HERO SECTION
# ============================================================

st.markdown("""
<div class="hero">
<div class="hero-label">TENTANG KAMI &nbsp; | &nbsp; KELOMPOK E</div>
<h1>Kenalan Sama Tim<br>Di Balik Website Ini</h1>
<p>Kami bikin dashboard ini supaya orang-orang nggak bingung baca data ekonomi AS. Semua grafik dan angka kami susun biar gampang dipahami siapa saja.</p>
<span class="hero-pill">👥 Kelompok E</span>
<span class="hero-pill">🎓 Analisis Data & Ekonomi</span>
<span class="hero-pill">🚀 Streamlit</span>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 5. FOTO TIM & TUJUAN PEMBUATAN WEBSITE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

def find_team_photo():
    for candidate in [
        BASE_DIR / "AhliEkonomi.jpeg",
        BASE_DIR / "AhliEkonomi.jpg",
        Path.cwd() / "AhliEkonomi.jpeg",
        Path.cwd() / "AhliEkonomi.jpg",
    ]:
        if candidate.exists():
            return str(candidate)
    return None

photo_col, story_col = st.columns([1.05, 1.35], gap="large")

with photo_col:
    st.markdown("""
<div class="section-label">FOTO TIM</div>
<div class="section-title">Kelompok E</div>
""", unsafe_allow_html=True)
    photo_path = find_team_photo()
    if photo_path:
        st.markdown('<div class="photo-frame">', unsafe_allow_html=True)
        img = Image.open(photo_path)
        st.image(img, caption="Tim Kelompok E", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("Foto **`AhliEkonomi.jpeg`** belum ketemu. Taruh di folder yang sama sama `page4.py` ya.")

with story_col:
    st.markdown("""
<div class="section-label">TUJUAN KAMI</div>
<div class="section-title">Kenapa Website Ini Dibuat?</div>
<div class="why-box">
<h3>Biar Data Ekonomi Nggak Lagi Terasa Rumit</h3>
<p>Selama ini, info soal peluang resesi, <b>yield curve</b>, <b>spread kredit</b>, <b>GDP</b>, sampai <b>sentimen berita</b> sering kepisah-pisah dan penuh istilah berat.</p>
<p>Lewat website ini, kami mau memudahkan mahasiswa, investor pemula, pelaku usaha, atau siapa pun yang penasaran buat <b>cek kondisi ekonomi AS di satu tempat</b>—tinggal geser tahun, lihat grafik, dan baca datanya.</p>
<p><b>Yang bikin lebih kepake:</b><br>
✓ Nggak perlu buka banyak situs atau ngolah CSV manual.<br>
✓ Grafik interaktif dari tahun 2000 sampai sekarang.<br>
✓ Ada halaman data buat cek isi tabel dan download CSV.<br>
✓ Bahasa yang lebih ringan buat bahan belajar atau diskusi.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 6. VISI, MISI & MANFAAT
# ============================================================

st.markdown("""
<div class="section-label">ARAH PROYEK</div>
<div class="section-title">Manfaat Buat Pembaca</div>
<div class="section-description">Hal-hal sederhana yang kami usahakan lewat dashboard ini.</div>
""", unsafe_allow_html=True)

v1, v2, v3 = st.columns(3)
with v1:
    st.markdown("""
<div class="info-card">
<h3>🎯 Visi</h3>
<p>Membantu orang-orang lebih peka sama perubahan ekonomi global lewat visualisasi yang jujur dan gampang dicerna.</p>
</div>
""", unsafe_allow_html=True)

with v2:
    st.markdown("""
<div class="info-card purple">
<h3>💡 Misi</h3>
<p>Menyatukan 6 dataset ekonomi dan berita ke dalam tampilan yang rapi, interaktif, dan nggak bikin pusing.</p>
</div>
""", unsafe_allow_html=True)

with v3:
    st.markdown("""
<div class="info-card cyan">
<h3>👥 Cocok Buat Siapa?</h3>
<p>Mahasiswa buat tugas/riset, pebisnis buat jaga-jaga rencana usaha, dan siapa saja yang mau ngerti arah ekonomi AS.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 7. ANGGOTA KELOMPOK E + LINK INSTAGRAM
# ============================================================

st.markdown("""
<div class="section-label">ANGGOTA TIM</div>
<div class="section-title">Kelompok E & Instagram</div>
<div class="section-description">Klik tombol Instagram di bawah tiap kartu buat langsung buka profilnya.</div>
""", unsafe_allow_html=True)

members = [
    (
        "P",
        "Putra",
        "@ptrahabibie",
        "https://www.instagram.com/ptrahabibie?dmpr=MXA0MTUxamhua25xZg==",
        "Peran: Analisis data, penyusunan alur dashboard, dan pengujian tampilan.",
        ""
    ),
    (
        "D",
        "Defira",
        "@defirarachim",
        "https://www.instagram.com/defirarachim?evlk=cmdpYzRqbWprc3A5&utm_source=qr",
        "Peran: Pengelolaan repositori, integrasi halaman, dan koordinasi tim.",
        "purple"
    ),
    (
        "J",
        "Joy",
        "@jovitadivanya",
        "https://www.instagram.com/jovitadivanya?evlk=MTJiZGliajBtdHA1bA==",
        "Peran: Desain antarmuka, visualisasi grafik, dan penyesuaian konten.",
        "cyan"
    ),
    (
        "N",
        "Novi",
        "@novikailaf_",
        "https://www.instagram.com/novikailaf_?avpt=MTEzc3R1ZzR6dDV4cg==",
        "Peran: Pengecekan dataset, ringkasan insight, dan penyiapan presentasi.",
        "green"
    ),
]

m_cols = st.columns(4)
for idx, (initial, name, handle, ig_url, desc, accent) in enumerate(members):
    with m_cols[idx]:
        st.markdown(f"""
<div class="member-card {accent}">
<div>
    <div class="member-avatar">{initial}</div>
    <div class="member-name">{name}</div>
    <div class="member-role">{handle}</div>
    <div class="member-desc">{desc}</div>
</div>
<div>
    <a class="ig-btn" href="{ig_url}" target="_blank" rel="noopener noreferrer">📸 Buka Instagram</a>
</div>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 8. TEKNOLOGI YANG DIPAKAI
# ============================================================

st.markdown("""
<div class="section-label">TOOLS</div>
<div class="section-title">Teknologi yang Kami Pakai</div>
""", unsafe_allow_html=True)

st.markdown("""
<div>
<span class="tech-pill">🐍 Python</span>
<span class="tech-pill">⚡ Streamlit</span>
<span class="tech-pill">🐼 Pandas</span>
<span class="tech-pill">📊 Plotly</span>
<span class="tech-pill">🖼️ Pillow</span>
<span class="tech-pill">🐙 GitHub</span>
</div>
""", unsafe_allow_html=True)

st.write("")

# ============================================================
# 9. PENUTUP & FOOTER
# ============================================================

st.markdown("""
<div class="why-box" style="text-align:center;">
<h3>Makasih Udah Mampir! 🙌</h3>
<p>Semoga dashboard ini kebantu buat baca tren ekonomi AS. Kalau mau cek angka atau grafiknya lagi, tinggal klik menu di sidebar kiri.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
<b>PELACAK PROBABILITAS RESESI AS</b><br>
Profil Tim — Kelompok E<br><br>
Analisis Data | 2000 – Sekarang<br>
Dibuat dengan Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)
