#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17 14:35
# Distributed under terms of the MIT license.

import streamlit as st
import pandas as pd
import plotly.express as px
import os

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Data Explorer | US Recession Probability Tracker",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS (Senada dengan Page 1: Cerah, Modern & Kontras Tinggi)
st.markdown("""
<style>
    /* Hero Banner Gradasi Ungu-Biru untuk Halaman Data */
    .data-hero {
        background: linear-gradient(135deg, #1e1b4b 0%, #3730a3 50%, #0284c7 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: white !important;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px rgba(55, 48, 163, 0.25);
        border: 1px solid rgba(255,255,255,0.12);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(56, 189, 248, 0.22);
        border: 1px solid #38bdf8;
        color: #e0f2fe;
        padding: 4px 14px;
        border-radius: 50px;
        font-size: 0.82rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0;
        color: #ffffff !important;
    }
    .hero-sub {
        font-size: 1rem;
        color: #e0e7ff !important;
        margin-top: 8px;
        max-width: 780px;
        line-height: 1.5;
    }

    /* Kartu Ringkasan Dataset Berwarna */
    .stat-card {
        border-radius: 16px;
        padding: 1.15rem 1.3rem;
        color: white !important;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.08);
        margin-bottom: 1rem;
        transition: transform 0.2s ease;
    }
    .stat-card:hover {
        transform: translateY(-3px);
    }
    .bg-indigo  { background: linear-gradient(135deg, #4f46e5, #818cf8); }
    .bg-cyan    { background: linear-gradient(135deg, #0891b2, #22d3ee); }
    .bg-emerald { background: linear-gradient(135deg, #059669, #34d399); }
    .bg-amber   { background: linear-gradient(135deg, #d97706, #fbbf24); }

    .stat-label {
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        opacity: 0.92;
        color: #ffffff !important;
    }
    .stat-value {
        font-size: 1.9rem;
        font-weight: 800;
        margin: 4px 0 2px 0;
        color: #ffffff !important;
    }
    .stat-sub {
        font-size: 0.8rem;
        opacity: 0.9;
        color: #ffffff !important;
    }

    /* Section Title */
    .section-title {
        font-size: 1.3rem;
        font-weight: 800;
        color: #0f172a;
        margin: 1.2rem 0 0.8rem 0;
        padding-bottom: 6px;
        border-bottom: 2px solid #e2e8f0;
    }

    /* Info Box */
    .info-box {
        background: linear-gradient(90deg, #f0f9ff 0%, #eef2ff 100%);
        border: 1px solid #bae6fd;
        border-left: 5px solid #0284c7;
        padding: 1rem 1.3rem;
        border-radius: 12px;
        color: #1e293b !important;
        margin-bottom: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# 3. Daftar Dataset yang Tersedia
DATASETS = {
    "📉 Recession Probability": {
        "file": "recession_probability.csv",
        "desc": "Data historis probabilitas resesi Amerika Serikat sebagai indikator utama risiko ekonomi."
    },
    "📐 Yield Curve": {
        "file": "yield_curve.csv",
        "desc": "Selisih imbal hasil obligasi pemerintah AS (Yield Curve Spread). Nilai negatif (inversi) sering menjadi sinyal peringatan resesi."
    },
    "💳 Credit Spreads": {
        "file": "credit_spreads.csv",
        "desc": "Selisih imbal hasil obligasi korporasi terhadap obligasi pemerintah AS yang mencerminkan risiko gagal bayar dan tekanan kredit."
    },
    "📈 GDP Growth": {
        "file": "gdp_growth.csv",
        "desc": "Data pertumbuhan Produk Domestik Bruto (GDP) AS yang menggambarkan kondisi ekonomi riil."
    },
    "🌐 Macro Indicators": {
        "file": "macro_indicators.csv",
        "desc": "Kumpulan indikator makroekonomi pendukung seperti inflasi, suku bunga, pengangguran, dan lainnya."
    },
    "📰 Macro News Sentiment": {
        "file": "macro_news_sentiment.csv",
        "desc": "Skor sentimen berita makroekonomi untuk menangkap perubahan ekspektasi dan psikologi pasar."
    }
}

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

# 4. HERO SECTION
st.markdown("""
<div class="data-hero">
    <div class="hero-badge">🗂️ PAGE 2 • DATA EXPLORER &amp; STATISTIK</div>
    <div class="hero-title">Eksplorasi Dataset Makroekonomi AS</div>
    <div class="hero-sub">
        Jelajahi, filter berdasarkan rentang waktu, lihat ringkasan statistik, periksa kualitas data (<i>missing values</i>), serta unduh 6 dataset utama yang digunakan dalam <b>US Recession Probability Tracker (2000–Present)</b>.
    </div>
</div>
""", unsafe_allow_html=True)

# 5. PILIH DATASET DI AREA UTAMA (LEBIH MENARIK & MUDAH DIAKSES)
st.markdown('<div class="section-title">🔎 Pilih Dataset untuk Dieksplorasi</div>', unsafe_allow_html=True)

sel_col1, sel_col2 = st.columns([2, 1])
with sel_col1:
    selected_label = st.selectbox(
        "Pilih sumber dataset:",
        list(DATASETS.keys()),
        index=0
    )
with sel_col2:
    meta = DATASETS[selected_label]
    df, date_col = load_csv(meta["file"])
    if df is not None:
        st.write("")
        st.download_button(
            label=f"⬇️ Download {meta['file']}",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name=meta["file"],
            mime="text/csv",
            use_container_width=True
        )

st.markdown(f"""
<div class="info-box">
    <b>📌 Tentang Dataset ({meta['file']}):</b> {meta['desc']}
</div>
""", unsafe_allow_html=True)

if df is None:
    st.error(f"File **`{meta['file']}`** tidak ditemukan di folder proyek. Pastikan file CSV berada di satu folder dengan `page2.py`.")
    st.stop()

# 6. FILTER RENTANG TANGGAL (JIKA ADA KOLOM TANGGAL)
df_filtered = df.copy()
if date_col is not None and df[date_col].notna().any():
    min_d = df[date_col].min().date()
    max_d = df[date_col].max().date()
    with st.expander("🗓️ Filter Rentang Tanggal (Klik untuk mengatur)", expanded=True):
        start_d, end_d = st.slider(
            "Geser untuk memilih periode analisis:",
            min_value=min_d,
            max_value=max_d,
            value=(min_d, max_d),
            format="YYYY-MM-DD"
        )
        mask = (df[date_col].dt.date >= start_d) & (df[date_col].dt.date <= end_d)
        df_filtered = df.loc[mask].reset_index(drop=True)

# 7. KARTU RINGKASAN KUALITAS DATA (BERWARNA & KONTRAS TINGGI)
total_rows = len(df_filtered)
total_cols = len(df_filtered.columns)
missing_vals = int(df_filtered.isna().sum().sum())
completeness = ((total_rows * total_cols - missing_vals) / (total_rows * total_cols) * 100) if total_rows * total_cols > 0 else 0

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
    <div class="stat-card bg-indigo">
        <div class="stat-label">📋 Total Baris Data</div>
        <div class="stat-value">{total_rows:,}</div>
        <div class="stat-sub">Sesuai filter aktif</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="stat-card bg-cyan">
        <div class="stat-label">🧱 Jumlah Kolom</div>
        <div class="stat-value">{total_cols}</div>
        <div class="stat-sub">{len(df_filtered.select_dtypes(include='number').columns)} kolom numerik</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="stat-card bg-emerald">
        <div class="stat-label">✅ Kelengkapan Data</div>
        <div class="stat-value">{completeness:.1f}%</div>
        <div class="stat-sub">Data terisi valid</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="stat-card bg-amber">
        <div class="stat-label">⚠️ Missing Values</div>
        <div class="stat-value">{missing_vals:,}</div>
        <div class="stat-sub">Nilai kosong terdeteksi</div>
    </div>
    """, unsafe_allow_html=True)

# 8. TAB INTERAKTIF UNTUK EKSPLORASI DATA
tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Tabel Data Interaktif",
    "📈 Grafik Tren & Distribusi",
    "📊 Statistik Deskriptif",
    "🛠️ Kualitas & Tipe Data"
])

num_cols = df_filtered.select_dtypes(include='number').columns.tolist()

with tab1:
    st.subheader("Pratinjau Data")
    rows_to_show = st.radio(
        "Tampilkan:",
        ["10 Data Terbaru", "10 Data Terlama", "Semua Data"],
        horizontal=True
    )
    if rows_to_show == "10 Data Terbaru":
        st.dataframe(df_filtered.tail(10), use_container_width=True, hide_index=True)
    elif rows_to_show == "10 Data Terlama":
        st.dataframe(df_filtered.head(10), use_container_width=True, hide_index=True)
    else:
        st.dataframe(df_filtered, use_container_width=True, hide_index=True)

with tab2:
    if num_cols:
        chosen_col = st.selectbox("Pilih kolom indikator untuk divisualisasikan:", num_cols)
        c_left, c_right = st.columns([3, 2])
        with c_left:
            if date_col is not None:
                fig_line = px.line(
                    df_filtered, x=date_col, y=chosen_col,
                    title=f"<b>Tren {chosen_col}</b>",
                    template="plotly_white",
                    color_discrete_sequence=["#4f46e5"]
                )
                fig_line.update_layout(height=360, hovermode="x unified", margin=dict(l=15, r=15, t=50, b=15))
                st.plotly_chart(fig_line, use_container_width=True)
            else:
                fig_bar = px.bar(
                    df_filtered.head(50), y=chosen_col,
                    title=f"<b>Nilai {chosen_col} (50 Baris Pertama)</b>",
                    template="plotly_white",
                    color_discrete_sequence=["#0891b2"]
                )
                fig_bar.update_layout(height=360, margin=dict(l=15, r=15, t=50, b=15))
                st.plotly_chart(fig_bar, use_container_width=True)

        with c_right:
            fig_hist = px.histogram(
                df_filtered, x=chosen_col,
                nbins=30,
                title=f"<b>Distribusi {chosen_col}</b>",
                template="plotly_white",
                color_discrete_sequence=["#059669"]
            )
            fig_hist.update_layout(height=360, margin=dict(l=15, r=15, t=50, b=15))
            st.plotly_chart(fig_hist, use_container_width=True)
    else:
        st.info("Dataset ini tidak memiliki kolom numerik untuk divisualisasikan.")

with tab3:
    if num_cols:
        st.subheader("Statistik Ringkasan (Numerik)")
        desc_df = df_filtered[num_cols].describe().T
        desc_df.columns = ["Count", "Mean (Rata-rata)", "Std Dev", "Min", "25% (Q1)", "Median (Q2)", "75% (Q3)", "Max"]
        st.dataframe(desc_df.style.format("{:.4f}"), use_container_width=True)
    else:
        st.info("Tidak ada kolom numerik untuk statistik deskriptif.")

with tab4:
    st.subheader("Pemeriksaan Struktur & Missing Values per Kolom")
    info_rows = []
    for col in df_filtered.columns:
        miss = int(df_filtered[col].isna().sum())
        pct = (miss / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
        info_rows.append({
            "Nama Kolom": col,
            "Tipe Data": str(df_filtered[col].dtype),
            "Data Kosong (Null)": miss,
            "Persentase Kosong (%)": round(pct, 2),
            "Status": "✅ Bersih" if miss == 0 else "⚠️ Perlu Cek"
        })
    st.dataframe(pd.DataFrame(info_rows), use_container_width=True, hide_index=True)

st.caption("© 2026 Proyek Kelompok E | Data Explorer — US Recession Probability Tracker (2000–Present)")