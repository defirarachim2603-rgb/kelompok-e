#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17 14:15
# Distributed under terms of the MIT license.

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="US Recession Probability Tracker (2000–Present)",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS: Modern, Colorful & High Contrast (Anti-Teks Tenggelam!)
st.markdown("""
<style>
    /* Hero Banner Gradasi Modern */
    .hero-box {
        background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #3b82f6 100%);
        padding: 2.5rem 2.2rem;
        border-radius: 18px;
        color: white !important;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px rgba(30, 58, 138, 0.25);
        border: 1px solid rgba(255,255,255,0.12);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(56, 189, 248, 0.2);
        border: 1px solid #38bdf8;
        color: #e0f2fe;
        padding: 4px 14px;
        border-radius: 50px;
        font-size: 0.82rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 12px;
    }
    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        line-height: 1.2;
        color: #ffffff !important;
    }
    .hero-sub {
        font-size: 1.05rem;
        color: #dbeafe !important;
        margin-top: 10px;
        max-width: 780px;
        line-height: 1.5;
    }

    /* Custom KPI Card dengan Aksen Warna Cerah */
    .kpi-card {
        border-radius: 16px;
        padding: 1.25rem 1.4rem;
        color: white !important;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.08);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 1rem;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.14);
    }
    .kpi-red    { background: linear-gradient(135deg, #e11d48, #fb7185); }
    .kpi-blue   { background: linear-gradient(135deg, #0284c7, #38bdf8); }
    .kpi-purple { background: linear-gradient(135deg, #7c3aed, #a78bfa); }
    .kpi-green  { background: linear-gradient(135deg, #059669, #34d399); }

    .kpi-label {
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        opacity: 0.92;
        color: #ffffff !important;
    }
    .kpi-value {
        font-size: 2.1rem;
        font-weight: 800;
        margin: 6px 0 4px 0;
        color: #ffffff !important;
    }
    .kpi-delta {
        font-size: 0.85rem;
        font-weight: 600;
        background: rgba(255, 255, 255, 0.22);
        display: inline-block;
        padding: 3px 10px;
        border-radius: 20px;
        color: #ffffff !important;
    }

    /* Highlight Card Cerah dengan Border Kiri Berwarna */
    .hl-card {
        background: #ffffff;
        border-radius: 14px;
        padding: 1.3rem 1.4rem;
        box-shadow: 0 4px 15px rgba(15, 23, 42, 0.06);
        border: 1px solid #e2e8f0;
        border-left: 6px solid #3b82f6;
        height: 100%;
    }
    .hl-card.rose   { border-left-color: #f43f5e; }
    .hl-card.amber  { border-left-color: #f59e0b; }
    .hl-card.emerald{ border-left-color: #10b981; }
    .hl-card h4 {
        color: #0f172a !important;
        font-weight: 700;
        margin: 0 0 8px 0;
        font-size: 1.08rem;
    }
    .hl-card p {
        color: #475569 !important;
        font-size: 0.92rem;
        line-height: 1.55;
        margin: 0;
    }

    /* Why Read Us Cards */
    .why-card {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1.2rem 1.3rem;
        margin-bottom: 0.8rem;
        height: 100%;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .why-card:hover {
        transform: translateY(-3px);
        border-color: #3b82f6;
    }
    .why-icon {
        font-size: 1.6rem;
        margin-bottom: 6px;
    }
    .why-title {
        color: #0f172a !important;
        font-weight: 700;
        font-size: 1.02rem;
        margin-bottom: 6px;
    }
    .why-text {
        color: #475569 !important;
        font-size: 0.9rem;
        line-height: 1.5;
        margin: 0;
    }
    .why-banner {
        background: linear-gradient(90deg, #1e293b 0%, #334155 100%);
        color: #f8fafc !important;
        padding: 1rem 1.4rem;
        border-radius: 12px;
        font-size: 0.95rem;
        margin-top: 0.5rem;
        margin-bottom: 1.2rem;
        border-left: 5px solid #38bdf8;
    }

    /* Callout Insight Box */
    .insight-box {
        background: linear-gradient(90deg, #eff6ff 0%, #f5f3ff 100%);
        border: 1px solid #c7d2fe;
        border-left: 5px solid #4f46e5;
        padding: 1.1rem 1.4rem;
        border-radius: 12px;
        color: #1e293b !important;
        margin: 1rem 0 1.5rem 0;
    }
    .section-title {
        font-size: 1.35rem;
        font-weight: 800;
        color: #0f172a;
        margin: 1.2rem 0 0.8rem 0;
        padding-bottom: 6px;
        border-bottom: 2px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

# 3. Fungsi Load Data Otomatis
@st.cache_data
def load_csv(filename):
    if os.path.exists(filename):
        df = pd.read_csv(filename)
        date_cols = [c for c in df.columns if any(k in c.lower() for k in ['date', 'time', 'period'])]
        if date_cols:
            df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors='coerce')
            df = df.sort_values(date_cols[0]).reset_index(drop=True)
            return df, date_cols[0]
        return df, None
    return None, None

def get_latest_numeric(df):
    if df is None or df.empty:
        return None, None, None
    num_cols = df.select_dtypes(include='number').columns.tolist()
    if not num_cols:
        return None, None, None
    col = num_cols[0]
    s = df[col].dropna()
    latest = s.iloc[-1]
    prev = s.iloc[-2] if len(s) > 1 else latest
    return col, latest, latest - prev

df_rec, date_rec = load_csv("recession_probability.csv")
df_yield, date_yield = load_csv("yield_curve.csv")
df_credit, date_credit = load_csv("credit_spreads.csv")
df_gdp, date_gdp = load_csv("gdp_growth.csv")
df_macro, date_macro = load_csv("macro_indicators.csv")
df_sent, date_sent = load_csv("macro_news_sentiment.csv")

# 4. HERO SECTION
st.markdown("""
<div class="hero-box">
    <div class="hero-badge">🚀 PROYEK KELOMPOK E • BIG DATA & ANALITIK MAKROEKONOMI</div>
    <div class="hero-title">US Recession Probability Tracker<br>(2000–Present)</div>
    <div class="hero-sub">
        Dashboard interaktif untuk memantau sinyal risiko resesi Amerika Serikat secara komprehensif melalui kombinasi indikator pasar obligasi, credit spreads, pertumbuhan ekonomi (GDP), dan analisis sentimen berita makro.
    </div>
</div>
""", unsafe_allow_html=True)

# Opsional: tampilkan gambar hero jika ada di folder
if os.path.exists("hero_banner.jpg"):
    st.image("hero_banner.jpg", use_container_width=True)

# 5. SNAPSHOT INDIKATOR TERKINI (KARTU BERWARNA & KONTRAS TINGGI)
st.markdown('<div class="section-title">📊 Snapshot Indikator Utama Terkini</div>', unsafe_allow_html=True)

_, v_rec, d_rec = get_latest_numeric(df_rec)
_, v_y, d_y = get_latest_numeric(df_yield)
_, v_cr, d_cr = get_latest_numeric(df_credit)
_, v_gdp, d_gdp = get_latest_numeric(df_gdp)

c1, c2, c3, c4 = st.columns(4)

with c1:
    val = f"{v_rec:.2f}" if v_rec is not None else "N/A"
    dlt = f"{'▲' if (d_rec or 0) >= 0 else '▼'} {d_rec:+.2f} vs prev" if d_rec is not None else "No data"
    st.markdown(f"""
    <div class="kpi-card kpi-red">
        <div class="kpi-label">📉 Recession Probability</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-delta">{dlt}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    val = f"{v_y:.2f}%" if v_y is not None else "N/A"
    dlt = f"{'▲' if (d_y or 0) >= 0 else '▼'} {d_y:+.2f}% vs prev" if d_y is not None else "No data"
    st.markdown(f"""
    <div class="kpi-card kpi-blue">
        <div class="kpi-label">📐 Yield Curve Spread</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-delta">{dlt}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    val = f"{v_cr:.2f}%" if v_cr is not None else "N/A"
    dlt = f"{'▲' if (d_cr or 0) >= 0 else '▼'} {d_cr:+.2f}% vs prev" if d_cr is not None else "No data"
    st.markdown(f"""
    <div class="kpi-card kpi-purple">
        <div class="kpi-label">💳 Credit Spread</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-delta">{dlt}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    val = f"{v_gdp:.2f}%" if v_gdp is not None else "N/A"
    dlt = f"{'▲' if (d_gdp or 0) >= 0 else '▼'} {d_gdp:+.2f}% vs prev" if d_gdp is not None else "No data"
    st.markdown(f"""
    <div class="kpi-card kpi-green">
        <div class="kpi-label">📈 GDP Growth</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-delta">{dlt}</div>
    </div>
    """, unsafe_allow_html=True)

# Kotak Insight Singkat Berwarna
status_resesi = "🔴 Tinggi / Waspada" if (v_rec is not None and v_rec >= 0.4) else "🟢 Relatif Rendah / Terkendali"
st.markdown(f"""
<div class="insight-box">
    <b>💡 Quick Market Pulse:</b> Berdasarkan pembacaan data terbaru, tingkat probabilitas resesi berada pada status <b>{status_resesi}</b>.
    Gunakan halaman-halaman analisis di sidebar untuk melihat korelasi mendalam antara <i>Yield Curve</i>, <i>Credit Spreads</i>, dan sentimen berita makro.
</div>
""", unsafe_allow_html=True)

# 6. HIGHLIGHT & FITUR UTAMA WEBSITE
st.markdown('<div class="section-title">✨ Highlight & Fitur Utama Website</div>', unsafe_allow_html=True)

h1, h2, h3 = st.columns(3)
with h1:
    st.markdown("""
    <div class="hl-card rose">
        <h4>📉 Multi-Indicator Recession Tracking</h4>
        <p>Menggabungkan probabilitas resesi historis sejak tahun 2000 dengan pergerakan <b>Yield Curve</b> dan <b>Credit Spreads</b> sebagai sinyal peringatan dini (<i>leading indicators</i>).</p>
    </div>
    """, unsafe_allow_html=True)

with h2:
    st.markdown("""
    <div class="hl-card emerald">
        <h4>🌐 Real Economy & Macro Context</h4>
        <p>Menyajikan keterkaitan langsung antara tekanan pasar keuangan dengan ekonomi riil melalui data <b>GDP Growth</b> dan indikator makroekonomi utama AS.</p>
    </div>
    """, unsafe_allow_html=True)

with h3:
    st.markdown("""
    <div class="hl-card amber">
        <h4>📰 Macro News Sentiment Analysis</h4>
        <p>Melengkapi angka statistik dengan analisis <b>sentimen berita makroekonomi</b> untuk membaca perubahan narasi dan ekspektasi risiko pasar.</p>
    </div>
    """, unsafe_allow_html=True)

# 7. MENGAPA PENTING MEMBACA WEBSITE KAMI
st.markdown('<div class="section-title">🎯 Mengapa Penting Membaca & Memantau Website Kami?</div>', unsafe_allow_html=True)

w1, w2 = st.columns(2)
with w1:
    st.markdown("""
    <div class="why-card">
        <div class="why-icon">⏰</div>
        <div class="why-title">Sinyal Peringatan Dini (Early Warning System)</div>
        <p class="why-text">Resesi tidak terjadi dalam semalam. Dengan memantau <b>Yield Curve</b> dan <b>Credit Spreads</b> sejak tahun 2000, Anda bisa mengenali tanda-tanda perlambatan ekonomi lebih cepat sebelum dampaknya terasa penuh.</p>
    </div>
    """, unsafe_allow_html=True)

with w2:
    st.markdown("""
    <div class="why-card">
        <div class="why-icon">💼</div>
        <div class="why-title">Mendukung Keputusan Investasi & Bisnis</div>
        <p class="why-text">Memahami siklus ekonomi AS membantu investor, pelaku usaha, dan mahasiswa ekonomi mengatur strategi risiko portofolio maupun perencanaan keuangan secara lebih terukur.</p>
    </div>
    """, unsafe_allow_html=True)

w3, w4 = st.columns(2)
with w3:
    st.markdown("""
    <div class="why-card">
        <div class="why-icon">📊</div>
        <div class="why-title">Data Riil + Sentimen Berita dalam Satu Tempat</div>
        <p class="why-text">Tidak perlu membuka banyak situs terpisah. Kami menyatukan angka makroekonomi kuantitatif (<b>GDP, Spread, Probabilitas</b>) dengan <b>sentimen berita</b> agar sudut pandang Anda lebih utuh.</p>
    </div>
    """, unsafe_allow_html=True)

with w4:
    st.markdown("""
    <div class="why-card">
        <div class="why-icon">🌍</div>
        <div class="why-title">Dampak Global ke Ekonomi Indonesia</div>
        <p class="why-text">Sebagai ekonomi terbesar dunia, gejolak ekonomi AS ikut memengaruhi nilai tukar, suku bunga, dan arus modal global—termasuk ke pasar keuangan Indonesia.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="why-banner">
    <b>💡 Cocok untuk siapa?</b> Mahasiswa ekonomi &amp; keuangan, investor ritel, analis data pemula, maupun siapa saja yang ingin memahami kesehatan ekonomi AS tanpa istilah yang rumit.
</div>
""", unsafe_allow_html=True)

# 8. GRAFIK INTERAKTIF UTAMA
st.markdown('<div class="section-title">📈 Visualisasi Tren Historis (2000–Present)</div>', unsafe_allow_html=True)

g1, g2 = st.columns(2)

with g1:
    if df_rec is not None and date_rec is not None:
        y_col = df_rec.select_dtypes(include='number').columns[0]
        fig_rec = px.area(
            df_rec, x=date_rec, y=y_col,
            title="<b>Historis Probabilitas Resesi AS</b>",
            template="plotly_white",
            color_discrete_sequence=["#e11d48"]
        )
        fig_rec.update_layout(height=370, margin=dict(l=15, r=15, t=50, b=15), hovermode="x unified")
        st.plotly_chart(fig_rec, use_container_width=True)
    else:
        st.warning("File `recession_probability.csv` belum ditemukan.")

with g2:
    if df_yield is not None and date_yield is not None:
        y_col = df_yield.select_dtypes(include='number').columns[0]
        fig_y = px.line(
            df_yield, x=date_yield, y=y_col,
            title="<b>Yield Curve Spread (Inversi &lt; 0 = Waspada)</b>",
            template="plotly_white",
            color_discrete_sequence=["#0284c7"]
        )
        fig_y.add_hline(y=0, line_dash="dash", line_color="#f59e0b", annotation_text="Batas Inversi (0%)")
        fig_y.update_layout(height=370, margin=dict(l=15, r=15, t=50, b=15), hovermode="x unified")
        st.plotly_chart(fig_y, use_container_width=True)
    else:
        st.warning("File `yield_curve.csv` belum ditemukan.")

# 9. STATUS DATASET
st.markdown('<div class="section-title">🗂️ Status Dataset Terhubung</div>', unsafe_allow_html=True)
dataset_info = [
    ("recession_probability.csv", "Probabilitas resesi AS", df_rec),
    ("yield_curve.csv", "Kurva imbal hasil obligasi AS", df_yield),
    ("credit_spreads.csv", "Spread kredit korporasi", df_credit),
    ("gdp_growth.csv", "Pertumbuhan GDP AS", df_gdp),
    ("macro_indicators.csv", "Indikator makroekonomi pendukung", df_macro),
    ("macro_news_sentiment.csv", "Skor sentimen berita makro", df_sent),
]

rows = [
    {
        "Nama File": fname,
        "Deskripsi": desc,
        "Jumlah Baris": len(df) if df is not None else 0,
        "Jumlah Kolom": len(df.columns) if df is not None else 0,
        "Status": "✅ Terhubung" if df is not None else "❌ Tidak Ditemukan"
    }
    for fname, desc, df in dataset_info
]
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.caption("© 2026 Proyek Kelompok E | US Recession Probability Tracker (2000–Present) • Dibuat dengan Streamlit & Plotly")