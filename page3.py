#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# Distributed under terms of the MIT license.

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Visualisasi | Pelacak Resesi AS",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - EXECUTIVE FINTECH BENTO DESIGN
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #f5f7fb;
    color: #0f172a;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    color: #f8fafc;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* HERO ASIMETRIS */
.hero-box {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #4f46e5 100%);
    border-radius: 26px;
    padding: 36px 38px;
    color: white;
    box-shadow: 0 20px 40px rgba(15, 23, 42, 0.16);
    height: 100%;
    position: relative;
    overflow: hidden;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.22);
    color: #bfdbfe;
    padding: 6px 14px;
    border-radius: 99px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 14px;
}

.hero-box h1 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(28px, 3.2vw, 42px);
    font-weight: 800;
    line-height: 1.15;
    margin: 0 0 12px 0;
    color: #ffffff;
}

.hero-box p {
    font-size: 15px;
    line-height: 1.7;
    color: #cbd5e1;
    margin-bottom: 16px;
}

.hero-badge {
    display: inline-block;
    background: rgba(56, 189, 248, 0.16);
    border: 1px solid rgba(56, 189, 248, 0.35);
    color: #e0f2fe;
    padding: 6px 13px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 600;
    margin-right: 8px;
    margin-top: 4px;
}

/* KARTU STATUS DI KANAN HERO */
.status-card {
    background: white;
    border-radius: 24px;
    padding: 24px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05);
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

/* KPI BENTO DENGAN TOP ACCENT */
.bento-kpi {
    background: white;
    border-radius: 18px;
    padding: 20px 22px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
    transition: transform 0.15s ease;
}

.bento-kpi-blue { border-top: 4px solid #2563eb; }
.bento-kpi-red { border-top: 4px solid #e11d48; }
.bento-kpi-purple { border-top: 4px solid #7c3aed; }
.bento-kpi-teal { border-top: 4px solid #0891b2; }

.bento-label {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.8px;
    color: #64748b;
    text-transform: uppercase;
}

.bento-value {
    font-family: 'Manrope', sans-serif;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
    color: #0f172a;
}

.bento-sub {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 4px;
}

/* STYLING TABS MODEL PILL */
div[data-baseweb="tab-list"] {
    gap: 8px;
    background: white;
    padding: 8px;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 12px rgba(15,23,42,0.03);
}

button[data-baseweb="tab"] {
    border-radius: 11px !important;
    padding: 10px 18px !important;
    font-weight: 600 !important;
    color: #475569 !important;
    border: none !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: #1e3a8a !important;
    color: #ffffff !important;
}

/* KOTAK INSIGHT */
.note-card {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 5px solid #2563eb;
    border-radius: 14px;
    padding: 16px 20px;
    margin-top: 12px;
    font-size: 14px;
    line-height: 1.65;
    color: #1e3a8a;
}

.section-head {
    font-family: 'Manrope', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: #0f172a;
    margin: 12px 0 4px 0;
}

.section-sub {
    font-size: 13.5px;
    color: #64748b;
    margin-bottom: 16px;
}

.footer {
    text-align: center;
    padding: 28px 10px 10px 10px;
    color: #94a3b8;
    font-size: 12px;
    border-top: 1px solid #e2e8f0;
    margin-top: 32px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. KAMUS LABEL BAHASA INDONESIA
# ============================================================

LABEL_SKOR = {
    "score_yc_10y2y": "Bunga 10Th–2Th",
    "score_yc_10y3m": "Bunga 10Th–3Bln",
    "score_sahm": "Aturan Sahm",
    "score_gdp": "Pertumbuhan GDP",
    "score_claims": "Klaim Pengangguran",
    "score_credit": "Tekanan Kredit",
    "score_lei": "Indikator Utama"
}

LABEL_KREDIT = {
    "baa_10y_spread": "Selisih BAA ke 10Th",
    "aaa_10y_spread": "Selisih AAA ke 10Th",
    "baa_aaa_spread": "Selisih BAA ke AAA",
    "hy_oas": "Obligasi Risiko Tinggi",
    "ig_oas": "Obligasi Aman"
}

LABEL_MAKRO = {
    "unemployment_rate": "Tingkat Pengangguran (%)",
    "cpi_yoy_pct": "Inflasi Tahunan / CPI (%)",
    "core_cpi_yoy_pct": "Inflasi Inti / Core CPI (%)",
    "core_pce_yoy_pct": "Inflasi Belanja / Core PCE (%)",
    "consumer_sentiment": "Kepercayaan Konsumen",
    "sahm_rule_indicator": "Indikator Sahm Rule",
    "m2_yoy_pct": "Pertumbuhan Uang Beredar (%)"
}

LABEL_KORELASI = {
    "recession_probability": "Peluang Resesi",
    "t10y2y": "Bunga 10Th–2Th",
    "t10y3m": "Bunga 10Th–3Bln",
    "unemployment_rate": "Pengangguran",
    "cpi_yoy_pct": "Inflasi",
    "baa_10y_spread": "Risiko Kredit",
    "gdp_growth_qoq_ann": "Pertumbuhan GDP",
    "consumer_sentiment": "Kepercayaan Konsumen"
}

LABEL_SENTIMEN = {
    "Positive": "Positif",
    "Neutral": "Netral",
    "Negative": "Negatif",
    "Unknown": "Lainnya"
}

# ============================================================
# 4. LOAD DATA
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

def load_dataset(candidate_names):
    for name in candidate_names:
        for path in [
            BASE_DIR / name,
            BASE_DIR / "data" / name,
            Path.cwd() / name,
            Path.cwd() / "data" / name
        ]:
            if path.exists():
                df = pd.read_csv(path)
                if "date" in df.columns:
                    df["date"] = pd.to_datetime(df["date"], errors="coerce")
                    df = df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
                return df
    return None

rp = load_dataset(["recession_probability.csv", "recession_probability_2.csv"])
yc = load_dataset(["yield_curve.csv", "yield_curve_2.csv"])
credit = load_dataset(["credit_spreads.csv", "credit_spreads_2.csv"])
gdp = load_dataset(["gdp_growth.csv", "gdp_growth_2.csv"])
macro = load_dataset(["macro_indicators.csv", "macro_indicators_2.csv"])
news = load_dataset(["macro_news_sentiment.csv", "macro_news_sentiment_2.csv"])

if rp is None:
    st.error("File `recession_probability.csv` belum ditemukan di folder proyek.")
    st.stop()

# ============================================================
# 5. SIDEBAR MODERN
# ============================================================

st.sidebar.markdown("""
<h2 style="color:white; margin-bottom:0;">📊 PANEL GRAFIK</h2>
<p style="font-size:13px; color:#94a3b8; margin-top:4px;">
Pelacak Peluang Resesi AS<br>Kelompok E
</p>
<hr style="border-color:#334155;">
""", unsafe_allow_html=True)

min_year = int(rp["date"].dt.year.min())
max_year = int(rp["date"].dt.year.max())
year_range = st.sidebar.slider(
    "🗓️ Filter Tahun Data:",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

st.sidebar.markdown("""
<hr style="border-color:#334155;">
<p style="font-size:12px; color:#cbd5e1; line-height:1.6;">
<b>Tips Presentasi:</b><br>
Geser filter tahun di atas untuk fokus ke momen krisis tertentu, seperti krisis 2008 atau pandemi 2020.
</p>
""", unsafe_allow_html=True)

def filter_by_year(df):
    if df is None or "date" not in df.columns:
        return df
    return df[(df["date"].dt.year >= year_range[0]) & (df["date"].dt.year <= year_range[1])].copy()

rp_f = filter_by_year(rp)
yc_f = filter_by_year(yc)
credit_f = filter_by_year(credit)
gdp_f = filter_by_year(gdp)
macro_f = filter_by_year(macro)
news_f = filter_by_year(news)

# Hitung angka ringkasan
latest_prob = float(rp_f["recession_probability"].dropna().iloc[-1]) if "recession_probability" in rp_f.columns else 0
avg_prob = float(rp_f["recession_probability"].mean()) if "recession_probability" in rp_f.columns else 0
max_prob = float(rp_f["recession_probability"].max()) if "recession_probability" in rp_f.columns else 0
inv_months = int((yc_f["t10y2y"] < 0).sum()) if (yc_f is not None and "t10y2y" in yc_f.columns) else 0
tech_rec_q = int((gdp_f["technical_recession"] == 1).sum()) if (gdp_f is not None and "technical_recession" in gdp_f.columns) else 0

if latest_prob < 30:
    status_label, status_color, status_bg = "Aman / Rendah", "#16a34a", "#dcfce7"
elif latest_prob < 50:
    status_label, status_color, status_bg = "Sedang", "#d97706", "#fef3c7"
elif latest_prob < 70:
    status_label, status_color, status_bg = "Waspada", "#ea580c", "#ffedd5"
else:
    status_label, status_color, status_bg = "Risiko Tinggi", "#dc2626", "#fee2e2"

# ============================================================
# 6. HERO ASIMETRIS (2 KOLOM)
# ============================================================

h_left, h_right = st.columns([1.75, 1])

with h_left:
    st.markdown(f"""
<div class="hero-box">
<div class="hero-tag">VISUALISASI INTERAKTIF &nbsp;•&nbsp; KELOMPOK E</div>
<h1>Eksplorasi Data & Grafik<br>Risiko Resesi AS</h1>
<p>Semua indikator penting ekonomi Amerika Serikat dirangkum dalam grafik interaktif berbahasa sederhana—mulai dari peluang resesi, bunga obligasi, risiko kredit, sampai nada berita terbaru.</p>
<span class="hero-badge">📅 Periode: {year_range[0]} – {year_range[1]}</span>
<span class="hero-badge">📈 Grafik Interaktif</span>
<span class="hero-badge">🎯 Mudah Dijelaskan</span>
</div>
""", unsafe_allow_html=True)

with h_right:
    banner_path = None
    for fname in ["ilustrasidata.jpeg", "viz_banner.jpg", "viz_banner.png", "ilustrasidata.jpg"]:
        for candidate in [BASE_DIR / fname, Path.cwd() / fname]:
            if candidate.exists():
                banner_path = str(candidate)
                break
        if banner_path:
            break

    st.markdown(f"""
<div class="status-card">
<div style="font-size:11px; font-weight:800; color:#64748b; letter-spacing:1px;">STATUS TERAKHIR DI PERIODE INI</div>
<div style="font-family:Manrope; font-size:38px; font-weight:800; color:#0f172a; margin:6px 0;">{latest_prob:.1f}%</div>
<div style="margin-bottom:14px;">
<span style="background:{status_bg}; color:{status_color}; padding:5px 12px; border-radius:99px; font-size:12px; font-weight:700;">
● {status_label}
</span>
</div>
<div style="font-size:12.5px; color:#64748b; line-height:1.6;">
Dihitung dari posisi terakhir rentang tahun <b>{year_range[0]}–{year_range[1]}</b>.
</div>
</div>
""", unsafe_allow_html=True)

# Tampilkan gambar ilustrasi sebagai banner tipis elegan di bawah hero jika file tersedia
if banner_path:
    st.write("")
    st.image(banner_path, use_container_width=True)

st.write("")

# ============================================================
# 7. BENTO KPI CARDS
# ============================================================

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
<div class="bento-kpi bento-kpi-blue">
<div class="bento-label">Rata-Rata Peluang</div>
<div class="bento-value" style="color:#2563eb">{avg_prob:.1f}%</div>
<div class="bento-sub">Periode {year_range[0]}–{year_range[1]}</div>
</div>
""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
<div class="bento-kpi bento-kpi-red">
<div class="bento-label">Puncak Tertinggi</div>
<div class="bento-value" style="color:#e11d48">{max_prob:.1f}%</div>
<div class="bento-sub">Nilai risiko paling besar</div>
</div>
""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
<div class="bento-kpi bento-kpi-purple">
<div class="bento-label">Bunga Terbalik (10Th–2Th)</div>
<div class="bento-value" style="color:#7c3aed">{inv_months} Bln</div>
<div class="bento-sub">Saat selisih di bawah 0%</div>
</div>
""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
<div class="bento-kpi bento-kpi-teal">
<div class="bento-label">Kuartal Resesi Teknis</div>
<div class="bento-value" style="color:#0891b2">{tech_rec_q} Qtr</div>
<div class="bento-sub">Saat GDP turun 2 kuartal</div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ============================================================
# 8. TAB VISUALISASI UTAMA
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📉 Peluang Resesi",
    "📐 Bunga Obligasi",
    "💳 Risiko Kredit",
    "📊 GDP & Ekonomi",
    "📰 Berita & Korelasi"
])

# --- TAB 1: PELUANG RESESI & SUB-SKOR ---
with tab1:
    st.markdown('<div class="section-head">Pergerakan Peluang Resesi AS</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Garis biru menunjukkan perkiraan peluang resesi dari waktu ke waktu. Area hijau = aman, kuning = sedang, merah = tinggi.</div>', unsafe_allow_html=True)

    c_left, c_right = st.columns([1.8, 1])

    with c_left:
        fig_rp = go.Figure()
        fig_rp.add_hrect(y0=0, y1=30, fillcolor="#dcfce7", opacity=0.45, line_width=0)
        fig_rp.add_hrect(y0=30, y1=50, fillcolor="#fef3c7", opacity=0.45, line_width=0)
        fig_rp.add_hrect(y0=50, y1=70, fillcolor="#ffedd5", opacity=0.45, line_width=0)
        fig_rp.add_hrect(y0=70, y1=100, fillcolor="#fee2e2", opacity=0.45, line_width=0)

        fig_rp.add_trace(go.Scatter(
            x=rp_f["date"], y=rp_f["recession_probability"],
            mode="lines", name="Peluang Resesi (%)",
            line=dict(color="#1d4ed8", width=3),
            fill="tozeroy", fillcolor="rgba(29,78,216,0.08)"
        ))
        fig_rp.update_layout(
            height=410, paper_bgcolor="white", plot_bgcolor="white",
            font=dict(family="DM Sans"), hovermode="x unified",
            yaxis=dict(title="Peluang (%)", range=[0, 100], gridcolor="#e2e8f0"),
            xaxis=dict(title="Tahun", showgrid=False),
            margin=dict(l=20, r=20, t=25, b=20)
        )
        st.plotly_chart(fig_rp, use_container_width=True)

    with c_right:
        score_cols = [c for c in LABEL_SKOR if c in rp_f.columns]
        if score_cols:
            latest_scores = rp_f[score_cols].dropna(how="all").iloc[-1]
            score_df = pd.DataFrame({
                "Indikator": [LABEL_SKOR[c] for c in latest_scores.index],
                "Skor": latest_scores.values
            }).dropna().sort_values("Skor", ascending=True)
            fig_sc = px.bar(
                score_df, x="Skor", y="Indikator", orientation="h",
                color="Skor", color_continuous_scale=["#22c55e", "#f59e0b", "#ef4444"],
                title="<b>Skor Penyumbang Risiko Terbaru</b>",
                template="plotly_white", text_auto=".1f"
            )
            fig_sc.update_layout(
                height=410, paper_bgcolor="white", plot_bgcolor="white",
                font=dict(family="DM Sans"), coloraxis_showscale=False,
                margin=dict(l=10, r=15, t=45, b=20)
            )
            st.plotly_chart(fig_sc, use_container_width=True)

# --- TAB 2: BUNGA OBLIGASI (YIELD CURVE) ---
with tab2:
    st.markdown('<div class="section-head">Selisih Bunga Obligasi (Yield Curve)</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Membandingkan bunga obligasi pemerintah AS jangka panjang dan jangka pendek.</div>', unsafe_allow_html=True)

    if yc_f is not None:
        c1, c2 = st.columns([1.6, 1])
        with c1:
            fig_yc = go.Figure()
            if "t10y2y" in yc_f.columns:
                fig_yc.add_trace(go.Scatter(
                    x=yc_f["date"], y=yc_f["t10y2y"], name="Selisih 10Th – 2Th",
                    mode="lines", line=dict(color="#1d4ed8", width=2.5)
                ))
            if "t10y3m" in yc_f.columns:
                fig_yc.add_trace(go.Scatter(
                    x=yc_f["date"], y=yc_f["t10y3m"], name="Selisih 10Th – 3Bln",
                    mode="lines", line=dict(color="#7c3aed", width=2.5)
                ))
            fig_yc.add_hline(y=0, line_dash="dash", line_color="#e11d48", annotation_text="Batas Bahaya (0%)")
            fig_yc.update_layout(
                title="<b>Selisih Bunga Jangka Panjang vs Pendek</b>",
                height=390, paper_bgcolor="white", plot_bgcolor="white",
                font=dict(family="DM Sans"), hovermode="x unified",
                yaxis=dict(title="Selisih (%)", gridcolor="#e2e8f0"),
                xaxis=dict(title="Tahun")
            )
            st.plotly_chart(fig_yc, use_container_width=True)

        with c2:
            maturities = [("3 Bln", "gs3m"), ("1 Th", "gs1"), ("2 Th", "gs2"), ("5 Th", "gs5"), ("10 Th", "gs10"), ("30 Th", "gs30")]
            avail = [(lbl, col) for lbl, col in maturities if col in yc_f.columns]
            if avail:
                last_row = yc_f.dropna(subset=[c for _, c in avail], how="all").iloc[-1]
                curve_df = pd.DataFrame({
                    "Tenor": [lbl for lbl, _ in avail],
                    "Bunga (%)": [last_row[col] for _, col in avail]
                })
                fig_curve = px.line(
                    curve_df, x="Tenor", y="Bunga (%)", markers=True,
                    title=f"<b>Bentuk Kurva Terbaru ({last_row['date']:%b %Y})</b>",
                    color_discrete_sequence=["#0891b2"], template="plotly_white"
                )
                fig_curve.update_traces(line=dict(width=3), marker=dict(size=9))
                fig_curve.update_layout(height=390, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"))
                st.plotly_chart(fig_curve, use_container_width=True)

        st.markdown("""
<div class="note-card">
<b>💡 Cara gampang bacanya:</b> Kalau garis turun di bawah garis merah <b>0%</b> (inversi), artinya bunga pinjaman jangka pendek lebih tinggi dari jangka panjang. Secara historis, kondisi ini sering muncul sebelum resesi AS.
</div>
""", unsafe_allow_html=True)
    else:
        st.warning("File `yield_curve.csv` belum ditemukan.")

# --- TAB 3: RISIKO KREDIT ---
with tab3:
    st.markdown('<div class="section-head">Tekanan Pasar Kredit & Obligasi Perusahaan</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Semakin tinggi angkanya, semakin besar kekhawatiran pasar terhadap risiko gagal bayar perusahaan.</div>', unsafe_allow_html=True)

    if credit_f is not None:
        avail_cr = {LABEL_KREDIT[c]: c for c in LABEL_KREDIT if c in credit_f.columns}
        chosen_labels = st.multiselect(
            "Pilih indikator risiko kredit yang mau ditampilkan:",
            list(avail_cr.keys()),
            default=list(avail_cr.keys())[:3]
        )
        if chosen_labels:
            plot_cr = credit_f[["date"] + [avail_cr[lbl] for lbl in chosen_labels]].rename(
                columns={avail_cr[lbl]: lbl for lbl in chosen_labels}
            )
            fig_cr = px.line(
                plot_cr, x="date", y=chosen_labels,
                labels={"date": "Tahun", "value": "Selisih Bunga (%)", "variable": "Indikator"},
                template="plotly_white",
                color_discrete_sequence=["#4f46e5", "#2563eb", "#0891b2", "#e11d48", "#d97706"]
            )
            fig_cr.update_layout(height=420, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"), hovermode="x unified")
            st.plotly_chart(fig_cr, use_container_width=True)
    else:
        st.warning("File `credit_spreads.csv` belum ditemukan.")

# --- TAB 4: GDP & EKONOMI MAKRO ---
with tab4:
    st.markdown('<div class="section-head">Pertumbuhan GDP & Indikator Ekonomi Riil</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Melihat apakah ekonomi AS sedang tumbuh sehat (hijau) atau melemah (merah).</div>', unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        if gdp_f is not None and "gdp_growth_qoq_ann" in gdp_f.columns:
            gdp_plot = gdp_f.dropna(subset=["gdp_growth_qoq_ann"]).copy()
            gdp_plot["Status"] = gdp_plot["gdp_growth_qoq_ann"].apply(lambda x: "Turun (<0%)" if x < 0 else "Tumbuh (≥0%)")
            fig_gdp = px.bar(
                gdp_plot, x="date", y="gdp_growth_qoq_ann", color="Status",
                color_discrete_map={"Turun (<0%)": "#e11d48", "Tumbuh (≥0%)": "#16a34a"},
                labels={"date": "Tahun", "gdp_growth_qoq_ann": "Pertumbuhan (%)"},
                title="<b>Pertumbuhan GDP per Kuartal (%)</b>",
                template="plotly_white"
            )
            fig_gdp.update_layout(height=390, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_gdp, use_container_width=True)

    with m2:
        if macro_f is not None:
            avail_m = {LABEL_MAKRO[c]: c for c in LABEL_MAKRO if c in macro_f.columns}
            if avail_m:
                pick_label = st.selectbox("Pilih Indikator Ekonomi:", list(avail_m.keys()), index=0)
                pick_col = avail_m[pick_label]
                fig_m = px.area(
                    macro_f, x="date", y=pick_col,
                    labels={"date": "Tahun", pick_col: pick_label},
                    title=f"<b>Tren {pick_label}</b>",
                    color_discrete_sequence=["#0891b2"], template="plotly_white"
                )
                fig_m.update_traces(line=dict(width=2.5), fillcolor="rgba(8,145,178,0.12)")
                fig_m.update_layout(height=330, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"), hovermode="x unified")
                st.plotly_chart(fig_m, use_container_width=True)

# --- TAB 5: BERITA & KORELASI ---
with tab5:
    st.markdown('<div class="section-head">Sentimen Berita & Hubungan Antar Indikator</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Perbandingan nada berita ekonomi serta seberapa erat hubungan antar indikator satu sama lain.</div>', unsafe_allow_html=True)

    s1, s2 = st.columns(2)
    with s1:
        if news_f is not None and "sentiment_cat" in news_f.columns:
            sent_series = news_f["sentiment_cat"].fillna("Unknown").astype(str).str.title().map(
                lambda x: LABEL_SENTIMEN.get(x, x)
            )
            sent_cnt = sent_series.value_counts().reset_index()
            sent_cnt.columns = ["Sentimen", "Jumlah Berita"]
            fig_pie = px.pie(
                sent_cnt, names="Sentimen", values="Jumlah Berita", hole=0.58,
                title="<b>Proporsi Sentimen Berita Ekonomi</b>",
                color_discrete_sequence=["#1d4ed8", "#7c3aed", "#0891b2", "#f59e0b", "#94a3b8"]
            )
            fig_pie.update_layout(height=380, paper_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Data `macro_news_sentiment.csv` belum tersedia.")

    with s2:
        avail_corr = [c for c in LABEL_KORELASI if c in rp_f.columns]
        if len(avail_corr) >= 3:
            corr_df = rp_f[avail_corr].rename(columns=LABEL_KORELASI)
            corr_matrix = corr_df.corr()
            fig_corr = px.imshow(
                corr_matrix, text_auto=".2f", aspect="auto",
                color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
                title="<b>Heatmap Korelasi Indikator Utama</b>"
            )
            fig_corr.update_layout(height=380, paper_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_corr, use_container_width=True)

# ============================================================
# 9. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>PELACAK PROBABILITAS RESESI AS — KELOMPOK E</b><br>
Halaman Visualisasi Interaktif &nbsp;|&nbsp; Analisis Data 2000 – Sekarang<br>
Dibuat dengan Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)