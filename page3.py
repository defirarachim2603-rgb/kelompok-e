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
    padding: 22px 22px 14px 22px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.05);
    text-align: center;
    min-height: 295px;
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
    min-height: 66px;
}

.member-email {
    color: #334155;
    font-size: 12px;
    font-weight: 600;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 6px 8px;
    margin-top: 8px;
    word-break: break-word;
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
# 3. HELPER GAMBAR & NAVIGASI
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

def find_image(filenames):
    for fname in filenames:
        for candidate in [
            BASE_DIR / fname,
            BASE_DIR / "assets" / fname,
            BASE_DIR / "images" / fname,
            Path.cwd() / fname,
            Path.cwd()
