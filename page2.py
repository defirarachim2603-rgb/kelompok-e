#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17 17:23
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
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - DESAIN MODERN (SENADA DENGAN PAGE 1 & 2)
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
    content: "GRAFIK";
    position: absolute;
    right: 28px;
    bottom: -48px;
    font-family: Manrope;
    font-weight: 800;
    font-size: 145px;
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

.kpi-card {
    background: white;
    padding: 20px 22px;
    border-radius: 20px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.06);
    min-height: 130px;
}

.kpi-label {
    color: #64748b;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-value {
    font-family: Manrope;
    font-size: 28px;
    font-weight: 800;
    color: #172554;
    margin-top: 8px;
}

.kpi-note {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 4px;
}

.insight-box {
    background: linear-gradient(110deg, #e8f2ff, #f0eaff);
    border: 1px solid #dce8ff;
    border-left: 5px solid #2563eb;
    padding: 18px 22px;
    border-radius: 16px;
    margin: 10px 0 18px 0;
}

.insight-box b {
    color: #172554;
}

.insight-box p {
    color: #475569;
    font-size: 14px;
    line-height: 1.7;
    margin: 4px 0 0 0;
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

### Visualisasi Data

Di halaman ini kamu bisa lihat grafik interaktif dari semua indikator ekonomi AS—mulai dari peluang resesi, yield curve, spread kredit, GDP, sampai sentimen berita.

---
""")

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
    st.error("File `recession_probability.csv` belum ketemu di folder proyek.")
    st.stop()

# Filter tahun global di sidebar
min_year = int(rp["date"].dt.year.min())
max_year = int(rp["date"].dt.year.max())
year_range = st.sidebar.slider(
    "🗓️ Pilih Rentang Tahun:",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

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

# ============================================================
# 5. BAGIAN HERO & GAMBAR ILUSTRASI
# ============================================================

st.markdown(f"""
<div class="hero">
<div class="hero-label">VISUALISASI INTERAKTIF &nbsp; | &nbsp; GRAFIK EKONOMI</div>
<h1>Lihat Tren Risiko Resesi<br>& Data Ekonomi AS</h1>
<p>Di sini semua angka diubah jadi grafik biar lebih gampang dibaca. Tinggal pilih tab yang mau dilihat, arahkan kursor ke grafiknya, atau geser rentang tahun di sebelah kiri.</p>
<span class="hero-pill">📈 Periode: {year_range[0]} – {year_range[1]}</span>
<span class="hero-pill">🔗 Banyak Indikator</span>
<span class="hero-pill">💡 Grafik Interaktif</span>
</div>
""", unsafe_allow_html=True)

st.write("")

# Tampilkan gambar ilustrasidata.jpeg.jpeg jika tersedia di folder
banner_path = None
for fname in ["ilustrasidata.jpeg.jpeg", "ilustrasidata.jpeg", "ilustrasidata.jpg", "ilustrasidata.png"]:
    for candidate in [BASE_DIR / fname, Path.cwd() / fname]:
        if candidate.exists():
            banner_path = str(candidate)
            break
    if banner_path:
        break

if banner_path:
    st.image(banner_path, use_container_width=True)
else:
    st.warning("Gambar **`ilustrasidata.jpeg.jpeg`** belum ketemu. Pastikan file-nya satu folder sama `page3.py` ya.")

st.write("")

# ============================================================
# 6. RINGKASAN ANGKA CEPAT (KPI)
# ============================================================

avg_prob = rp_f["recession_probability"].mean() if "recession_probability" in rp_f.columns else 0
max_prob = rp_f["recession_probability"].max() if "recession_probability" in rp_f.columns else 0
inv_months = int((yc_f["t10y2y"] < 0).sum()) if (yc_f is not None and "t10y2y" in yc_f.columns) else 0
tech_rec_q = int((gdp_f["technical_recession"] == 1).sum()) if (gdp_f is not None and "technical_recession" in gdp_f.columns) else 0

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">RATA-RATA PELUANG</div>
<div class="kpi-value" style="color:#2563eb">{avg_prob:.1f}%</div>
<div class="kpi-note">Selama {year_range[0]}–{year_range[1]}</div>
</div>
""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">REKOR PALING TINGGI</div>
<div class="kpi-value" style="color:#dc2626">{max_prob:.1f}%</div>
<div class="kpi-note">Puncak risiko di periode ini</div>
</div>
""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">LAMA INVERSI 10Y–2Y</div>
<div class="kpi-value" style="color:#7c3aed">{inv_months} Bln</div>
<div class="kpi-note">Saat selisih bunga &lt; 0%</div>
</div>
""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">KUARTAL RESESI TEKNIS</div>
<div class="kpi-value" style="color:#0891b2">{tech_rec_q} Qtr</div>
<div class="kpi-note">Berdasarkan data GDP</div>
</div>
""", unsafe_allow_html=True)

st.write("")

# ============================================================
# 7. TABS VISUALISASI UTAMA
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📉 Peluang & Sub-Skor",
    "📐 Yield Curve & Inversi",
    "💳 Credit Spreads",
    "📊 GDP & Data Makro",
    "📰 Berita & Korelasi"
])

# --- TAB 1: RECESSION PROBABILITY & SUB-SCORES ---
with tab1:
    st.markdown("""
<div class="section-label">PELACAKAN RESESI</div>
<div class="section-title">Naik-Turunnya Peluang Resesi & Skor Risiko</div>
""", unsafe_allow_html=True)

    fig_rp = go.Figure()
    fig_rp.add_hrect(y0=0, y1=30, fillcolor="#dcfce7", opacity=0.45, line_width=0)
    fig_rp.add_hrect(y0=30, y1=50, fillcolor="#fef3c7", opacity=0.45, line_width=0)
    fig_rp.add_hrect(y0=50, y1=70, fillcolor="#ffedd5", opacity=0.45, line_width=0)
    fig_rp.add_hrect(y0=70, y1=100, fillcolor="#fee2e2", opacity=0.45, line_width=0)

    fig_rp.add_trace(go.Scatter(
        x=rp_f["date"], y=rp_f["recession_probability"],
        mode="lines", name="Peluang Resesi (%)",
        line=dict(color="#2563eb", width=3),
        fill="tozeroy", fillcolor="rgba(37,99,235,0.08)"
    ))
    fig_rp.update_layout(
        height=400, paper_bgcolor="white", plot_bgcolor="white",
        font=dict(family="DM Sans"), hovermode="x unified",
        yaxis=dict(title="Peluang (%)", range=[0, 100], gridcolor="#e9eff8"),
        xaxis=dict(title="Tahun", showgrid=False),
        margin=dict(l=20, r=20, t=30, b=20)
    )
    st.plotly_chart(fig_rp, use_container_width=True)

    score_cols = [c for c in ["score_yc_10y2y", "score_yc_10y3m", "score_sahm", "score_gdp", "score_claims", "score_credit", "score_lei"] if c in rp_f.columns]
    if score_cols:
        st.markdown("#### Skor Tiap Indikator Risiko (Data Paling Baru)")
        latest_scores = rp_f[score_cols].dropna(how="all").iloc[-1]
        score_df = pd.DataFrame({
            "Indikator": [c.replace("score_", "").upper() for c in latest_scores.index],
            "Skor": latest_scores.values
        }).dropna()
        fig_sc = px.bar(
            score_df, x="Indikator", y="Skor", color="Skor",
            color_continuous_scale=["#22c55e", "#f59e0b", "#ef4444"],
            template="plotly_white", text_auto=".1f"
        )
        fig_sc.update_layout(height=340, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"))
        st.plotly_chart(fig_sc, use_container_width=True)

# --- TAB 2: YIELD CURVE ---
with tab2:
    st.markdown("""
<div class="section-label">PASAR OBLIGASI</div>
<div class="section-title">Pergerakan Yield Curve & Tanda Inversi</div>
""", unsafe_allow_html=True)

    if yc_f is not None:
        c1, c2 = st.columns([3, 2])
        with c1:
            spread_cols = [c for c in ["t10y2y", "t10y3m"] if c in yc_f.columns]
            fig_yc = go.Figure()
            colors = {"t10y2y": "#2563eb", "t10y3m": "#7c3aed"}
            for sc in spread_cols:
                fig_yc.add_trace(go.Scatter(
                    x=yc_f["date"], y=yc_f[sc], name=sc.upper(),
                    mode="lines", line=dict(color=colors.get(sc, "#0891b2"), width=2.5)
                ))
            fig_yc.add_hline(y=0, line_dash="dash", line_color="#dc2626", annotation_text="Batas Inversi (0%)")
            fig_yc.update_layout(
                title="<b>Selisih Bunga Obligasi: 10Y–2Y & 10Y–3M</b>",
                height=390, paper_bgcolor="white", plot_bgcolor="white",
                font=dict(family="DM Sans"), hovermode="x unified",
                yaxis=dict(title="Selisih (pp)", gridcolor="#e9eff8")
            )
            st.plotly_chart(fig_yc, use_container_width=True)

        with c2:
            maturities = [("3M", "gs3m"), ("1Y", "gs1"), ("2Y", "gs2"), ("5Y", "gs5"), ("10Y", "gs10"), ("30Y", "gs30")]
            avail = [(lbl, col) for lbl, col in maturities if col in yc_f.columns]
            if avail:
                last_row = yc_f.dropna(subset=[c for _, c in avail], how="all").iloc[-1]
                curve_df = pd.DataFrame({
                    "Tenor": [lbl for lbl, _ in avail],
                    "Yield (%)": [last_row[col] for _, col in avail]
                })
                fig_curve = px.line(
                    curve_df, x="Tenor", y="Yield (%)", markers=True,
                    title=f"<b>Bentuk Kurva Terbaru ({last_row['date']:%b %Y})</b>",
                    color_discrete_sequence=["#0891b2"], template="plotly_white"
                )
                fig_curve.update_traces(line=dict(width=3), marker=dict(size=9))
                fig_curve.update_layout(height=390, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"))
                st.plotly_chart(fig_curve, use_container_width=True)

        st.markdown("""
<div class="insight-box">
<b>💡 Cara gampang bacanya:</b> Kalau garis <b>T10Y2Y</b> atau <b>T10Y3M</b> turun di bawah garis merah <b>0 (inversi)</b>, artinya bunga obligasi jangka pendek lebih tinggi dari yang jangka panjang. Di masa lalu, kejadian ini sering muncul sebelum resesi AS.
</div>
""", unsafe_allow_html=True)
    else:
        st.warning("File `yield_curve.csv` belum ketemu di folder proyek.")

# --- TAB 3: CREDIT SPREADS ---
with tab3:
    st.markdown("""
<div class="section-label">RISIKO KREDIT PERUSAHAAN</div>
<div class="section-title">Seberapa Tegang Pasar Kredit?</div>
""", unsafe_allow_html=True)

    if credit_f is not None:
        cr_cols = [c for c in ["baa_10y_spread", "aaa_10y_spread", "baa_aaa_spread", "hy_oas", "ig_oas"] if c in credit_f.columns]
        chosen_cr = st.multiselect("Pilih indikator yang mau ditampilkan:", cr_cols, default=cr_cols[:3])
        if chosen_cr:
            fig_cr = px.line(
                credit_f, x="date", y=chosen_cr,
                title="<b>Pergerakan Credit Spreads</b>",
                template="plotly_white",
                color_discrete_sequence=["#7c3aed", "#2563eb", "#0891b2", "#e11d48", "#d97706"]
            )
            fig_cr.update_layout(height=420, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"), hovermode="x unified")
            st.plotly_chart(fig_cr, use_container_width=True)
    else:
        st.warning("File `credit_spreads.csv` belum ketemu di folder proyek.")

# --- TAB 4: GDP & MACRO INDICATORS ---
with tab4:
    st.markdown("""
<div class="section-label">EKONOMI RIIL</div>
<div class="section-title">Pertumbuhan GDP & Data Makro Lainnya</div>
""", unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    with m1:
        if gdp_f is not None and "gdp_growth_qoq_ann" in gdp_f.columns:
            gdp_plot = gdp_f.dropna(subset=["gdp_growth_qoq_ann"]).copy()
            gdp_plot["Status"] = gdp_plot["gdp_growth_qoq_ann"].apply(lambda x: "Turun (<0%)" if x < 0 else "Tumbuh (≥0%)")
            fig_gdp = px.bar(
                gdp_plot, x="date", y="gdp_growth_qoq_ann", color="Status",
                color_discrete_map={"Turun (<0%)": "#e11d48", "Tumbuh (≥0%)": "#16a34a"},
                title="<b>Pertumbuhan GDP per Kuartal (%)</b>",
                template="plotly_white"
            )
            fig_gdp.update_layout(height=380, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_gdp, use_container_width=True)

    with m2:
        if macro_f is not None:
            macro_choices = [c for c in ["unemployment_rate", "cpi_yoy_pct", "core_cpi_yoy_pct", "core_pce_yoy_pct", "consumer_sentiment", "sahm_rule_indicator", "m2_yoy_pct"] if c in macro_f.columns]
            if macro_choices:
                pick_m = st.selectbox("Pilih Indikator Makro:", macro_choices, index=0)
                fig_m = px.area(
                    macro_f, x="date", y=pick_m,
                    title=f"<b>Tren {pick_m}</b>",
                    color_discrete_sequence=["#0891b2"], template="plotly_white"
                )
                fig_m.update_traces(line=dict(width=2.5), fillcolor="rgba(8,145,178,0.12)")
                fig_m.update_layout(height=320, paper_bgcolor="white", plot_bgcolor="white", font=dict(family="DM Sans"), hovermode="x unified")
                st.plotly_chart(fig_m, use_container_width=True)

# --- TAB 5: NEWS SENTIMENT & CORRELATION ---
with tab5:
    st.markdown("""
<div class="section-label">SENTIMEN & HUBUNGAN DATA</div>
<div class="section-title">Nada Berita Ekonomi & Korelasi Indikator</div>
""", unsafe_allow_html=True)

    s1, s2 = st.columns(2)
    with s1:
        if news_f is not None and "sentiment_cat" in news_f.columns:
            sent_cnt = news_f["sentiment_cat"].fillna("Unknown").astype(str).str.title().value_counts().reset_index()
            sent_cnt.columns = ["Sentimen", "Artikel"]
            fig_pie = px.pie(
                sent_cnt, names="Sentimen", values="Artikel", hole=0.58,
                title="<b>Perbandingan Nada Berita Ekonomi</b>",
                color_discrete_sequence=["#2563eb", "#7c3aed", "#0891b2", "#f59e0b", "#94a3b8"]
            )
            fig_pie.update_layout(height=370, paper_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Data `macro_news_sentiment.csv` belum tersedia.")

    with s2:
        corr_cols = [c for c in ["recession_probability", "t10y2y", "t10y3m", "unemployment_rate", "cpi_yoy_pct", "baa_10y_spread", "gdp_growth_qoq_ann", "consumer_sentiment"] if c in rp_f.columns]
        if len(corr_cols) >= 3:
            corr_matrix = rp_f[corr_cols].corr()
            fig_corr = px.imshow(
                corr_matrix, text_auto=".2f", aspect="auto",
                color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
                title="<b>Korelasi Antar Indikator Utama</b>"
            )
            fig_corr.update_layout(height=370, paper_bgcolor="white", font=dict(family="DM Sans"))
            st.plotly_chart(fig_corr, use_container_width=True)

# ============================================================
# 8. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>PELACAK PROBABILITAS RESESI AS</b><br>
Visualisasi Data — Grafik Interaktif Ekonomi AS<br><br>
Analisis Historis | 2000 – Sekarang<br>
Dibuat dengan Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)