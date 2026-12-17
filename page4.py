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
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Profil Tim | US Recession Probability Tracker",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - MODERN FINANCIAL DESIGN (MATCHING PAGE 1-3)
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
    content: "TEAM";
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
.info-card.green  { border-top-color: #16a34a; }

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
    font-size: 16px;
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
# 📊 ECONOMIC OUTLOOK

### Profil Kelompok E

Kenali tim di balik **US Recession Probability Tracker (2000–Present)**, visi misi proyek, serta teknologi yang kami gunakan.

---
""")

st.sidebar.info("📧 Kontak Akademik:\nanung@trisakti.ac.id")

# ============================================================
# 4. HERO SECTION
# ============================================================

st.markdown("""
<div class="hero">
<div class="hero-label">ABOUT US &nbsp; | &nbsp; PROYEK KELOMPOK E</div>
<h1>Meet The Team Behind<br>US Recession Tracker</h1>
<p>Kami adalah tim mahasiswa yang menggabungkan analisis ekonomi makro, pengolahan data, dan visualisasi interaktif untuk membantu masyarakat memahami risiko resesi Amerika Serikat dengan cara yang mudah, jelas, dan berbasis data.</p>
<span class="hero-pill">👥 Kelompok E</span>
<span class="hero-pill">🎓 Big Data & Makroekonomi</span>
<span class="hero-pill">🚀 Built with Streamlit</span>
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
<div class="section-label">OUR TEAM</div>
<div class="section-title">Kelompok E — Ahli Ekonomi</div>
""", unsafe_allow_html=True)
    photo_path = find_team_photo()
    if photo_path:
        st.markdown('<div class="photo-frame">', unsafe_allow_html=True)
        img = Image.open(photo_path)
        st.image(img, caption="Tim Pengembang — Kelompok E (Ahli Ekonomi)", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("Foto **`AhliEkonomi.jpeg`** belum ditemukan di folder proyek. Pastikan file `AhliEkonomi.jpeg` berada di satu folder yang sama dengan `page4.py`.")

with story_col:
    st.markdown("""
<div class="section-label">OUR PURPOSE</div>
<div class="section-title">Mengapa Kami Membuat Website Ini?</div>
<div class="why-box">
<h3>Menjadikan Data Makroekonomi Lebih Mudah Dipahami Semua Orang</h3>
<p>Data ekonomi seperti <b>Yield Curve</b>, <b>Credit Spreads</b>, <b>GDP</b>, dan <b>Sentimen Berita</b> sering kali tersebar di berbagai situs dan dipenuhi istilah teknis yang sulit dipahami oleh pembaca umum.</p>
<p>Kami membangun <b>US Recession Probability Tracker</b> agar siapa saja—baik mahasiswa, investor ritel, pelaku bisnis, maupun masyarakat umum—dapat <b>memantau sinyal risiko resesi AS dalam satu tempat</b> dengan visualisasi yang interaktif, transparan, dan langsung bisa dieksplorasi.</p>
<p><b>Nilai Utama yang Kami Hadirkan:</b><br>
✓ <b>Akses Mudah:</b> Tidak perlu mengolah CSV mentah sendiri.<br>
✓ <b>Visual Jelas:</b> Grafik interaktif untuk membaca tren historis sejak tahun 2000.<br>
✓ <b>Data Transparan:</b> Dilengkapi halaman eksplorasi data & statistik deskriptif.<br>
✓ <b>Edukatif:</b> Membantu meningkatkan literasi ekonomi makro & manajemen risiko.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 6. VISI, MISI & TARGET PENGGUNA
# ============================================================

st.markdown("""
<div class="section-label">VISION & MISSION</div>
<div class="section-title">Tujuan Strategis & Manfaat Platform</div>
<div class="section-description">Komitmen kami dalam menyajikan informasi ekonomi yang akurat, rapi, dan mudah diakses.</div>
""", unsafe_allow_html=True)

v1, v2, v3 = st.columns(3)
with v1:
    st.markdown("""
<div class="info-card">
<h3>🎯 Visi Kami</h3>
<p>Menjadi dashboard analitik edukatif yang membantu masyarakat membaca arah ekonomi global dan mengenali tanda-tanda perlambatan ekonomi AS lebih awal berbasis bukti data.</p>
</div>
""", unsafe_allow_html=True)

with v2:
    st.markdown("""
<div class="info-card purple">
<h3>💡 Misi Kami</h3>
<p>Menyatukan 6 dataset makroekonomi dan sentimen berita ke dalam antarmuka web yang ramah pengguna, modern, interaktif, dan mendukung pengambilan keputusan yang lebih terukur.</p>
</div>
""", unsafe_allow_html=True)

with v3:
    st.markdown("""
<div class="info-card cyan">
<h3>👥 Siapa yang Terbantu?</h3>
<p><b>Mahasiswa</b> untuk referensi riset & tugas, <b>Investor</b> untuk memantau siklus risiko pasar, serta <b>Pelaku Usaha</b> untuk mengantisipasi dampak perlambatan ekonomi global.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 7. STRUKTUR ANGGOTA KELOMPOK E
# ============================================================

st.markdown("""
<div class="section-label">TEAM MEMBERS</div>
<div class="section-title">Anggota & Pembagian Peran Kelompok E</div>
<div class="section-description">Susunan anggota, NIM, dan tanggung jawab utama dalam proyek US Recession Probability Tracker.</div>
""", unsafe_allow_html=True)

members = [
    (
        "1",
        "Jovita Divanya Srituka",
        "NIM: 02100240501010",
        "Project Lead & UI/UX",
        "Merancang arsitektur halaman Home, tema visual dashboard, serta koordinasi keseluruhan proyek.",
        ""
    ),
    (
        "2",
        "Defira Rachim",
        "NIM: 021002401008",
        "Data Engineering",
        "Mengelola 6 dataset CSV, pembersihan data, pemeriksaan missing values, dan halaman Data Explorer.",
        "purple"
    ),
    (
        "3",
        "Novi Kaila Febriana",
        "NIM: 021002401002",
        "Data Visualization",
        "Membangun grafik interaktif Plotly, analisis Yield Curve, Credit Spreads, dan korelasi indikator.",
        "cyan"
    ),
    (
        "4",
        "Putra Habibie Rudiny",
        "NIM: 021002405007",
        "Economic Analysis",
        "Menyusun interpretasi makroekonomi, narasi profil tim, dan pengujian akhir aplikasi Streamlit.",
        "green"
    ),
]

m_cols = st.columns(4)
for idx, (initial, name, nim, role, desc, accent) in enumerate(members):
    with m_cols[idx]:
        st.markdown(f"""
<div class="member-card {accent}">
<div class="member-avatar">{initial}</div>
<div class="member-name">{name}</div>
<div style="font-size:12px;color:#475569;font-weight:700;margin-bottom:8px;">{nim}</div>
<div class="member-role">{role}</div>
<div class="member-desc">{desc}</div>
</div>
""", unsafe_allow_html=True)

