#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17 15:18
# Distributed under terms of the MIT license.

"""
Halaman 3 (Visualisasi Mendalam & Pola Risiko) - US Recession Probability Tracker (2000–Present)
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Visualisasi Mendalam | US Recession Probability Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS (Modern, Colorful & High Contrast - Senada dengan Page 1 & 2)
st.markdown("""
<style>
    /* Hero Banner Gradasi Teal-Rose-Navy untuk Halaman Visualisasi */
    .viz-hero {
        background: linear-gradient(135deg, #0f172a 0%, #be123c 55%, #f97316 100%);
        padding: 2rem 2.2rem;
        border-radius: 18px;
        color: white !important;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px rgba(190, 18, 60, 0.25);
        border: 1px solid rgba(255,255,255,0.14);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.55);
        color: #fff7ed;
        padding: 4px 14px;
        border-radius: 50px;
        font-size: 0.82rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 2.25rem;
        font-weight: 800;
        margin: 0;
        color: #ffffff !important;
        line-height: 1.2;
    }
    .hero-sub {
        font-size: 1rem;
        color: #ffedd5 !important;
        margin-top: 8px;
        max-width: 820px;
        line-height: 1.5;
    }

    /* Section Title */
    .section-title {
        font-size: 1.32rem;
        font-weight: 800;
        color: #0f172a;
        margin: 1.4rem 0 0.7rem 0;
        padding-bottom: 6px;
        border-bottom: 2px solid #e2e8f0;
    }

    /* Insight Card Berwarna */
    .viz-insight {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 6px solid #e11d48;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        margin-bottom: 1rem;
        height: 100%;
    }
    .viz-insight.blue   { border-left-color: #0284c7; }
    .viz-insight.purple { border-left-color: #7c3aed; }
    .viz-insight.amber  { border-left-color: #d97706; }
    .viz-insight h4 {
        color: #0f172a !important;
        margin: 0 0 6px 0;
        font-size: 1.02rem;
        font-weight: 700;
    }
    .viz-insight p {
        color: #475569 !important;
        margin: 0;
        font-size: 0.9rem;
        line-height: 1.5;
    }

    /* Mini KPI Pill */
    .pill-card {
        border-radius: 14px;
        padding: 1rem 1.2rem;
        color: white !important;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
        margin-bottom: 1rem;
    }
    .pill-rose   { background: linear-gradient(135deg, #e11d48, #fb7185); }
    .pill-indigo { background: linear-gradient(135deg, #4f46e5, #818cf8); }
    .pill-teal   { background: linear-gradient(135deg, #0d9488, #2dd4bf); }
    .pill-orange { background: linear-gradient(135deg, #ea580c, #fb923c); }
    .pill-label  { font-size: 0.78rem; font-weight: 700; text-transform: uppercase; opacity: 0.92; color: #fff !important; }
    .pill-val    { font-size: 1.75rem; font-weight: 800; margin: 4px 0; color: #fff !important; }
    .pill-sub    { font-size: 0.8rem; opacity: 0.9; color: #fff !important; }
</style>
""", unsafe_allow_html=True)

# 3. Fungsi Load & Gabungkan Semua Dataset Secara Otomatis
@st.cache_data
def load_and_monthly(filename, prefix):
    if not os.path.exists(filename):
        return None
    df = pd.read_csv(filename)
    date_cols = [c for c in df.columns if any(k in c.lower() for k in ['date', 'time', 'period'])]
    if not date_cols:
        return None
    dcol = date_cols[0]
    df[dcol] = pd.to_datetime(df[dcol], errors='coerce')
    df = df.dropna(subset=[dcol]).sort_values(dcol)
    num_cols = df.select_dtypes(include='number').columns.tolist()
    if not num_cols:
        return None
    df = df[[dcol] + num_cols].copy()
    df["month"] = df[dcol].dt.to_period("M").dt.to_timestamp()
    # Rata-rata per bulan agar semua frekuensi (harian/bulanan/kuartalan) sinkron
    df_m = df.groupby("month", as_index=False)[num_cols].mean()
    # Beri nama yang jelas jika hanya 1 kolom numerik
    rename_map = {}
    for c in num_cols:
        rename_map[c] = c if c.lower().startswith(prefix.lower()) else f"{prefix}: {c}"
    df_m = df_m.rename(columns=rename_map)
    return df_m

@st.cache_data
def build_master_df():
    sources = [
        ("recession_probability.csv", "Recession"),
        ("yield_curve.csv", "Yield"),
        ("credit_spreads.csv", "Credit"),
        ("gdp_growth.csv", "GDP"),
        ("macro_indicators.csv", "Macro"),
        ("macro_news_sentiment.csv", "Sentiment"),
    ]
    master = None
    for fname, pref in sources:
        sub = load_and_monthly(fname, pref)
        if sub is not None:
            if master is None:
                master = sub
            else:
                master = pd.merge(master, sub, on="month", how="outer")
    if master is not None:
        master = master.sort_values("month").reset_index(drop=True)
        # Isi gap kuartalan GDP secara forward-fill terbatas agar korelasi & radar tetap penuh
        master = master.ffill(limit=3)
    return master

master = build_master_df()

# 4. HERO SECTION
st.markdown("""
<div class="viz-hero">
    <div class="hero-badge">📊 PAGE 3 • VISUALISASI MENDALAM &amp; POLA RISIKO</div>
    <div class="hero-title">Visualisasi Mendalam: Anatomi Risiko Resesi AS</div>
    <div class="hero-sub">
        Analisis visual hubungan antarindikator makroekonomi, perbandingan kondisi <b>Risiko Tinggi vs Normal</b> (Profil DNA), peta korelasi (Heatmap), serta eksplorasi tren historis sejak tahun 2000.
    </div>
</div>
""", unsafe_allow_html=True)

if master is None or master.empty:
    st.error("Dataset belum ditemukan di folder proyek. Pastikan file CSV (`recession_probability.csv`, `yield_curve.csv`, dll.) berada di satu folder dengan `page3.py`.")
    st.stop()

# Filter Rentang Tahun di Sidebar / Atas
min_y = int(master["month"].dt.year.min())
max_y = int(master["month"].dt.year.max())
year_range = st.slider("🗓️ Pilih Rentang Tahun Analisis:", min_y, max_y, (min_y, max_y))
df_v = master[(master["month"].dt.year >= year_range[0]) & (master["month"].dt.year <= year_range[1])].copy()

num_cols = [c for c in df_v.columns if c != "month" and df_v[c].notna().sum() > 3]
rec_cols = [c for c in num_cols if c.startswith("Recession:")]
rec_col = rec_cols[0] if rec_cols else num_cols[0]

# Threshold status risiko resesi
default_thresh = float(np.nanpercentile(df_v[rec_col], 75)) if df_v[rec_col].notna().any() else 0.3
df_v["Status_Risiko"] = np.where(df_v[rec_col] >= default_thresh, "Risiko Tinggi (Waspada)", "Kondisi Normal")

# 5. MINI KPI STRIP
high_pct = (df_v["Status_Risiko"] == "Risiko Tinggi (Waspada)").mean() * 100
corr_with_rec = df_v[num_cols].corr()[rec_col].drop(rec_col, errors="ignore").dropna()
top_pos = corr_with_rec.idxmax() if not corr_with_rec.empty else "N/A"
top_pos_val = corr_with_rec.max() if not corr_with_rec.empty else 0

p1, p2, p3, p4 = st.columns(4)
with p1:
    st.markdown(f"""
    <div class="pill-card pill-rose">
        <div class="pill-label">🚨 Bulan Risiko Tinggi</div>
        <div class="pill-val">{high_pct:.1f}%</div>
        <div class="pill-sub">Ambang ≥ {default_thresh:.2f}</div>
    </div>
    """, unsafe_allow_html=True)
with p2:
    st.markdown(f"""
    <div class="pill-card pill-indigo">
        <div class="pill-label">📅 Total Bulan Dianalisis</div>
        <div class="pill-val">{len(df_v):,}</div>
        <div class="pill-sub">Periode {year_range[0]}–{year_range[1]}</div>
    </div>
    """, unsafe_allow_html=True)
with p3:
    st.markdown(f"""
    <div class="pill-card pill-teal">
        <div class="pill-label">🔗 Total Indikator Aktif</div>
        <div class="pill-val">{len(num_cols)}</div>
        <div class="pill-sub">Dari seluruh CSV terhubung</div>
    </div>
    """, unsafe_allow_html=True)
with p4:
    short_name = top_pos.split(": ")[-1][:18] if top_pos != "N/A" else "N/A"
    st.markdown(f"""
    <div class="pill-card pill-orange">
        <div class="pill-label">🔥 Korelasi Positif Terkuat</div>
        <div class="pill-val">{top_pos_val:+.2f}</div>
        <div class="pill-sub">{short_name}</div>
    </div>
    """, unsafe_allow_html=True)

# 6. BARIS UTAMA: RADAR CHART (PROFIL DNA) & CORRELATION HEATMAP (Sesuai Layout Contoh!)
st.markdown('<div class="section-title">🧬 Profil DNA &amp; Peta Korelasi Antarindikator</div>', unsafe_allow_html=True)

col_left, col_right = st.columns(2)

with col_left:
    st.markdown("#### Profil DNA: Risiko Tinggi vs Kondisi Normal")
    st.caption("Perbandingan rata-rata indikator utama (dinormalisasi ke skala 0–100):")
    radar_candidates = [c for c in num_cols if c != rec_col][:8]
    if len(radar_candidates) >= 3:
        # Normalisasi Min-Max 0-100 agar semua indikator bisa dibandingkan dalam 1 radar
        norm_df = df_v[radar_candidates].copy()
        for c in radar_candidates:
            cmin, cmax = norm_df[c].min(), norm_df[c].max()
            norm_df[c] = ((norm_df[c] - cmin) / (cmax - cmin) * 100) if cmax > cmin else 50
        norm_df["Status_Risiko"] = df_v["Status_Risiko"].values

        grp = norm_df.groupby("Status_Risiko")[radar_candidates].mean()
        labels = [c.split(": ")[-1][:20] for c in radar_candidates]

        fig_radar = go.Figure()
        if "Risiko Tinggi (Waspada)" in grp.index:
            vals_h = grp.loc["Risiko Tinggi (Waspada)"].tolist()
            fig_radar.add_trace(go.Scatterpolar(
                r=vals_h + [vals_h[0]],
                theta=labels + [labels[0]],
                fill="toself",
                name="Risiko Tinggi (Waspada)",
                line=dict(color="#e11d48", width=3),
                fillcolor="rgba(225, 29, 72, 0.25)"
            ))
        if "Kondisi Normal" in grp.index:
            vals_n = grp.loc["Kondisi Normal"].tolist()
            fig_radar.add_trace(go.Scatterpolar(
                r=vals_n + [vals_n[0]],
                theta=labels + [labels[0]],
                fill="toself",
                name="Kondisi Normal",
                line=dict(color="#06b6d4", width=3),
                fillcolor="rgba(6, 182, 212, 0.22)"
            ))

        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            height=430,
            margin=dict(l=40, r=40, t=30, b=40),
            legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5),
            template="plotly_white"
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    else:
        st.info("Dibutuhkan minimal 3 indikator numerik berbeda untuk menampilkan Radar Chart.")

with col_right:
    st.markdown("#### Peta Korelasi Antarvariabel Utama")
    st.caption(f"Menunjukkan kekuatan hubungan linier antarindikator terhadap `{rec_col}`:")
    heat_cols = [rec_col] + [c for c in num_cols if c != rec_col][:9]
    corr_mat = df_v[heat_cols].corr().round(2)
    short_labels = [c.split(": ")[-1][:18] for c in heat_cols]
    corr_mat.index = short_labels
    corr_mat.columns = short_labels

    fig_heat = px.imshow(
        corr_mat,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1,
        aspect="auto",
        labels=dict(color="Korelasi")
    )
    fig_heat.update_layout(
        height=430,
        margin=dict(l=10, r=10, t=30, b=10),
        template="plotly_white"
    )
    st.plotly_chart(fig_heat, use_container_width=True)

# 7. ANALISIS INTERAKTIF LANJUTAN (TABS)
st.markdown('<div class="section-title">🔬 Eksplorasi Hubungan &amp; Tren Multi-Indikator</div>', unsafe_allow_html=True)

t1, t2, t3 = st.tabs([
    "📉 Bandingkan Dua Indikator",
    "🎯 Scatter Plot Risiko Resesi",
    "🔥 Peringkat Pendorong Risiko"
])

with t1:
    c_sel1, c_sel2 = st.columns(2)
    with c_sel1:
        ind_a = st.selectbox("Indikator Utama (Sumbu Kiri):", num_cols, index=0)
    with c_sel2:
        default_b = 1 if len(num_cols) > 1 else 0
        ind_b = st.selectbox("Indikator Pembanding (Sumbu Kanan):", num_cols, index=default_b)

    fig_dual = go.Figure()
    fig_dual.add_trace(go.Scatter(
        x=df_v["month"], y=df_v[ind_a],
        name=ind_a, line=dict(color="#e11d48", width=2.5),
        fill="tozeroy", fillcolor="rgba(225, 29, 72, 0.10)"
    ))
    fig_dual.add_trace(go.Scatter(
        x=df_v["month"], y=df_v[ind_b],
        name=ind_b, yaxis="y2", line=dict(color="#0284c7", width=2.5)
    ))
    fig_dual.update_layout(
        title=f"<b>Perbandingan Tren: {ind_a} vs {ind_b}</b>",
        yaxis=dict(title=ind_a, color="#e11d48"),
        yaxis2=dict(title=ind_b, overlaying="y", side="right", color="#0284c7"),
        hovermode="x unified",
        height=400,
        template="plotly_white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=20, r=20, t=65, b=20)
    )
    st.plotly_chart(fig_dual, use_container_width=True)

with t2:
    other_cols = [c for c in num_cols if c != rec_col]
    if other_cols:
        x_ind = st.selectbox("Pilih indikator untuk sumbu X terhadap Probabilitas Resesi:", other_cols)
        fig_sc = px.scatter(
            df_v.dropna(subset=[x_ind, rec_col]),
            x=x_ind, y=rec_col,
            color="Status_Risiko",
            color_discrete_map={"Risiko Tinggi (Waspada)": "#e11d48", "Kondisi Normal": "#06b6d4"},
            title=f"<b>Hubungan {x_ind} vs {rec_col}</b>",
            hover_data=["month"],
            template="plotly_white"
        )
        fig_sc.update_layout(height=400, margin=dict(l=20, r=20, t=55, b=20))
        st.plotly_chart(fig_sc, use_container_width=True)
    else:
        st.info("Belum ada indikator tambahan untuk Scatter Plot.")

with t3:
    if not corr_with_rec.empty:
        rank_df = corr_with_rec.sort_values().reset_index()
        rank_df.columns = ["Indikator", "Korelasi"]
        rank_df["Arah"] = np.where(rank_df["Korelasi"] >= 0, "Positif (Searah Risiko)", "Negatif (Berlawanan)")
        fig_rank = px.bar(
            rank_df, x="Korelasi", y="Indikator", orientation="h",
            color="Arah",
            color_discrete_map={"Positif (Searah Risiko)": "#e11d48", "Negatif (Berlawanan)": "#0284c7"},
            title=f"<b>Peringkat Korelasi terhadap {rec_col}</b>",
            template="plotly_white"
        )
        fig_rank.add_vline(x=0, line_dash="dash", line_color="#64748b")
        fig_rank.update_layout(height=420, margin=dict(l=20, r=20, t=55, b=20))
        st.plotly_chart(fig_rank, use_container_width=True)
    else:
        st.info("Data korelasi belum cukup untuk ditampilkan.")

# 8. KARTU INTERPRETASI SINGKAT
st.markdown('<div class="section-title">💡 Cara Membaca Visualisasi Ini</div>', unsafe_allow_html=True)
i1, i2, i3 = st.columns(3)
with i1:
    st.markdown("""
    <div class="viz-insight">
        <h4>🧬 Radar Chart (Profil DNA)</h4>
        <p>Semakin lebar area merah muda (<b>Risiko Tinggi</b>) dibanding area biru (<b>Normal</b>), semakin jelas indikator tersebut melonjak saat tekanan resesi meningkat.</p>
    </div>
    """, unsafe_allow_html=True)
with i2:
    st.markdown("""
    <div class="viz-insight blue">
        <h4>🔥 Peta Korelasi (Heatmap)</h4>
        <p>Warna <b>merah pekat</b> mendekati <b>+1</b> berarti searah dengan kenaikan risiko resesi; warna <b>biru pekat</b> mendekati <b>-1</b> berarti bergerak berlawanan arah.</p>
    </div>
    """, unsafe_allow_html=True)
with i3:
    st.markdown("""
    <div class="viz-insight amber">
        <h4>📉 Dual-Axis Trend</h4>
        <p>Gunakan tab <i>Bandingkan Dua Indikator</i> untuk melihat apakah <b>Yield Curve</b> atau <b>Credit Spread</b> bergerak lebih dulu sebelum probabilitas resesi naik.</p>
    </div>
    """, unsafe_allow_html=True)

st.caption("© 2026 Proyek Kelompok E | Visualisasi Mendalam — US Recession Probability Tracker (2000–Present)")