#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-17
# Distributed under terms of the MIT license.

import os

import pandas as pd
import plotly.express as px
import streamlit as st

# =====================================================================
# 1. KONFIGURASI HALAMAN
# =====================================================================
st.set_page_config(
    page_title="US Recession Probability Tracker (2000–Present)",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================================
# 2. TEMA: MIDNIGHT AURORA (ubah warna cukup di blok :root)
# =====================================================================
st.markdown(
    """
<style>
:root{
  --bg:#f7f3ef;
  --surface:#fffdfb;
  --surface-soft:#f1e9e4;
  --border:#e7d9d1;
  --text:#332a2b;
  --muted:#887878;
  --rose:#b8757c;
  --plum:#765568;
  --sage:#829487;
  --gold:#b99a68;
  --ink:#45363d;
}
.stApp{background:var(--bg);color:var(--text);}
[data-testid="stAppViewContainer"]{background:var(--bg);}
section[data-testid="stSidebar"]{
  background:#eee4df;
  border-right:1px solid var(--border);
}
section[data-testid="stSidebar"] *{color:var(--ink);}
[data-testid="stHeader"]{background:rgba(247,243,239,.88);}
.stCaption,[data-testid="stCaptionContainer"]{color:var(--muted)!important;}
h1,h2,h3,h4{color:var(--ink)!important;letter-spacing:-.035em;}
.stMarkdown p{line-height:1.7;}
div[data-testid="stDataFrame"]{border:1px solid var(--border);border-radius:14px;overflow:hidden;}
.stButton>button{
  background:var(--plum);color:#fff;border:0;border-radius:999px;
  padding:.55rem 1.15rem;transition:all .2s ease;
}
.stButton>button:hover{background:var(--rose);color:#fff;border:0;}

/* HERO — editorial cover */
.hero-box{
  position:relative;overflow:hidden;
  background:linear-gradient(118deg,#45363d 0%,#765568 58%,#b8757c 100%);
  padding:3.1rem 2.8rem;border-radius:26px;margin-bottom:1.8rem;
  border:1px solid rgba(255,255,255,.22);
  box-shadow:0 18px 45px rgba(87,62,72,.16);
}
.hero-box:after{
  content:"";position:absolute;width:300px;height:300px;border-radius:50%;
  right:-75px;top:-125px;border:1px solid rgba(255,255,255,.22);
  box-shadow:0 0 0 28px rgba(255,255,255,.035),0 0 0 58px rgba(255,255,255,.025);
}
.hero-badge{
  display:inline-block;background:rgba(255,255,255,.13);
  border:1px solid rgba(255,255,255,.35);color:#f8e9df;
  padding:6px 14px;border-radius:50px;font-size:.76rem;font-weight:650;
  letter-spacing:1.2px;margin-bottom:18px;
}
.hero-title{font-family:Georgia,serif;font-size:clamp(2.25rem,4vw,3.5rem);
  font-weight:500;margin:0;line-height:1.08;color:#fff!important;letter-spacing:-.04em;}
.hero-sub{font-size:1rem;color:#f3e8e6!important;margin-top:15px;
  max-width:780px;line-height:1.75;}

/* KPI — soft paper cards */
.kpi-card{
  border-radius:19px;padding:1.35rem 1.45rem;background:var(--surface);
  border:1px solid var(--border);border-top:3px solid var(--accent);
  transition:transform .22s ease,box-shadow .22s ease;margin-bottom:1rem;
  box-shadow:0 7px 22px rgba(77,57,61,.045);
}
.kpi-card:hover{transform:translateY(-4px);box-shadow:0 15px 28px rgba(77,57,61,.10);}
.kpi-red{--accent:var(--rose);}
.kpi-blue{--accent:#829487;}
.kpi-purple{--accent:var(--plum);}
.kpi-green{--accent:#9b9c70;}
.kpi-label{font-size:.78rem;font-weight:700;text-transform:uppercase;
  letter-spacing:1px;color:var(--muted)!important;}
.kpi-value{font-family:Georgia,serif;font-size:2.25rem;font-weight:500;
  margin:8px 0 5px;color:var(--accent)!important;}
.kpi-delta{font-size:.82rem;font-weight:600;background:var(--surface-soft);
  display:inline-block;padding:5px 11px;border-radius:20px;color:var(--ink)!important;}

/* Editorial highlight cards */
.hl-card,.why-card{
  background:var(--surface);border:1px solid var(--border);border-radius:18px;
  padding:1.35rem 1.45rem;height:100%;margin-bottom:.85rem;
  box-shadow:0 7px 22px rgba(77,57,61,.035);
}
.hl-card{border-left:4px solid var(--accent);}
.hl-card.rose{--accent:var(--rose);}
.hl-card.amber{--accent:var(--gold);}
.hl-card.emerald{--accent:var(--sage);}
.hl-card h4{color:var(--ink)!important;font-family:Georgia,serif;
  font-weight:600;margin:0 0 9px;font-size:1.12rem;}
.hl-card p{color:var(--muted)!important;font-size:.92rem;line-height:1.7;margin:0;}
.why-card{transition:transform .22s ease,border-color .22s ease;}
.why-card:hover{transform:translateY(-3px);border-color:#c79ca0;}
.why-icon{font-size:1.55rem;margin-bottom:9px;}
.why-title{color:var(--ink)!important;font-family:Georgia,serif;
  font-weight:600;font-size:1.08rem;margin-bottom:7px;}
.why-text{color:var(--muted)!important;font-size:.9rem;line-height:1.7;margin:0;}
.why-banner{
  background:linear-gradient(105deg,#eee3dd,#f5e9e5);color:var(--ink)!important;
  padding:1.15rem 1.45rem;border-radius:15px;font-size:.94rem;
  margin:.6rem 0 1.3rem;border:1px solid var(--border);
  border-left:4px solid var(--rose);
}

/* Section headings and insight */
.insight-box{
  background:#f0e7e8;border:1px solid #e2ced2;border-left:4px solid var(--rose);
  padding:1.15rem 1.45rem;border-radius:15px;color:var(--ink)!important;
  margin:1rem 0 1.5rem;line-height:1.7;
}
.section-title{
  font-family:Georgia,serif;font-size:1.5rem;font-weight:600;color:var(--ink);
  margin:1.55rem 0 .9rem;padding-bottom:9px;
  border-bottom:1px solid var(--border);letter-spacing:-.025em;
}
hr{border-color:var(--border);}
@media (max-width: 768px){
  .hero-box{padding:2rem 1.5rem;border-radius:20px;}
  .hero-title{font-size:2.25rem;}
}
</style>
""",
    unsafe_allow_html=True,
)


# =====================================================================
# 3. FUNGSI BANTU
# =====================================================================
@st.cache_data
def load_csv(filename):
    """Baca CSV, deteksi kolom tanggal, urutkan. Return (df, nama_kolom_tanggal)."""
    if not os.path.exists(filename):
        return None, None
    df = pd.read_csv(filename)
    date_cols = [c for c in df.columns if any(k in c.lower() for k in ["date", "time", "period"])]
    if date_cols:
        df[date_cols[0]] = pd.to_datetime(df[date_cols[0]], errors="coerce")
        df = df.sort_values(date_cols[0]).reset_index(drop=True)
        return df, date_cols[0]
    return df, None


def first_numeric_col(df):
    """Nama kolom numerik pertama, atau None."""
    if df is None or df.empty:
        return None
    cols = df.select_dtypes(include="number").columns.tolist()
    return cols[0] if cols else None


def get_latest_numeric(df):
    """Return (nama_kolom, nilai_terbaru, selisih_vs_sebelumnya)."""
    col = first_numeric_col(df)
    if col is None:
        return None, None, None
    s = df[col].dropna()
    if s.empty:
        return None, None, None
    latest = s.iloc[-1]
    prev = s.iloc[-2] if len(s) > 1 else latest
    return col, latest, latest - prev


def kpi_card(css_class, label, value, delta, unit=""):
    val = f"{value:.2f}{unit}" if value is not None else "N/A"
    if delta is not None:
        arrow = "▲" if delta >= 0 else "▼"
        dlt = f"{arrow} {delta:+.2f}{unit} vs prev"
    else:
        dlt = "No data"
    st.markdown(
        f"""
    <div class="kpi-card {css_class}">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-delta">{dlt}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def style_fig(fig):
    """Layout grafik agar serasi dengan tema gelap."""
    fig.update_layout(
        height=390,
        margin=dict(l=18, r=18, t=58, b=18),
        hovermode="x unified",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#5b4b50", family="Arial"),
        title_font=dict(color="#45363d", family="Georgia", size=17),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(gridcolor="#e7d9d1", zerolinecolor="#d8c8c1")
    fig.update_yaxes(gridcolor="#e7d9d1", zerolinecolor="#d8c8c1")
    return fig


# =====================================================================
# 4. LOAD DATA
# =====================================================================
df_rec, date_rec = load_csv("recession_probability.csv")
df_yield, date_yield = load_csv("yield_curve.csv")
df_credit, date_credit = load_csv("credit_spreads.csv")
df_gdp, date_gdp = load_csv("gdp_growth.csv")
df_macro, date_macro = load_csv("macro_indicators.csv")
df_sent, date_sent = load_csv("macro_news_sentiment.csv")

# =====================================================================
# 5. HERO
# =====================================================================
st.markdown(
    """
<div class="hero-box">
    <div class="hero-badge">🚀 PROYEK KELOMPOK E • BIG DATA & ANALITIK MAKROEKONOMI</div>
    <div class="hero-title">US Recession Probability Tracker<br>(2000–Present)</div>
    <div class="hero-sub">
        Dashboard interaktif untuk memantau sinyal risiko resesi Amerika Serikat secara komprehensif
        melalui kombinasi indikator pasar obligasi, credit spreads, pertumbuhan ekonomi (GDP),
        dan analisis sentimen berita makro.
    </div>
</div>
""",
    unsafe_allow_html=True,
)

if os.path.exists("hero_banner.jpg"):
    st.image("hero_banner.jpg", use_container_width=True)

# =====================================================================
# 6. SNAPSHOT INDIKATOR
# =====================================================================
st.markdown('<div class="section-title">📊 Snapshot Indikator Utama Terkini</div>', unsafe_allow_html=True)

_, v_rec, d_rec = get_latest_numeric(df_rec)
_, v_y, d_y = get_latest_numeric(df_yield)
_, v_cr, d_cr = get_latest_numeric(df_credit)
_, v_gdp, d_gdp = get_latest_numeric(df_gdp)

c1, c2, c3, c4 = st.columns(4)
with c1:
    kpi_card("kpi-red", "📉 Recession Probability", v_rec, d_rec)
with c2:
    kpi_card("kpi-blue", "📐 Yield Curve Spread", v_y, d_y, "%")
with c3:
    kpi_card("kpi-purple", "💳 Credit Spread", v_cr, d_cr, "%")
with c4:
    kpi_card("kpi-green", "📈 GDP Growth", v_gdp, d_gdp, "%")

status_resesi = (
    "🔴 Tinggi / Waspada" if (v_rec is not None and v_rec >= 0.4) else "🟢 Relatif Rendah / Terkendali"
)
st.markdown(
    f"""
<div class="insight-box">
    <b>💡 Quick Market Pulse:</b> Berdasarkan pembacaan data terbaru, tingkat probabilitas resesi
    berada pada status <b>{status_resesi}</b>. Gunakan halaman-halaman analisis di sidebar untuk
    melihat korelasi mendalam antara <i>Yield Curve</i>, <i>Credit Spreads</i>, dan sentimen berita makro.
</div>
""",
    unsafe_allow_html=True,
)

# =====================================================================
# 7. HIGHLIGHT & FITUR
# =====================================================================
st.markdown('<div class="section-title">✨ Highlight & Fitur Utama Website</div>', unsafe_allow_html=True)

h1, h2, h3 = st.columns(3)
with h1:
    st.markdown(
        """
    <div class="hl-card rose">
        <h4>📉 Multi-Indicator Recession Tracking</h4>
        <p>Menggabungkan probabilitas resesi historis sejak tahun 2000 dengan pergerakan
        <b>Yield Curve</b> dan <b>Credit Spreads</b> sebagai sinyal peringatan dini
        (<i>leading indicators</i>).</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
with h2:
    st.markdown(
        """
    <div class="hl-card emerald">
        <h4>🌐 Real Economy & Macro Context</h4>
        <p>Menyajikan keterkaitan langsung antara tekanan pasar keuangan dengan ekonomi riil
        melalui data <b>GDP Growth</b> dan indikator makroekonomi utama AS.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
with h3:
    st.markdown(
        """
    <div class="hl-card amber">
        <h4>📰 Macro News Sentiment Analysis</h4>
        <p>Melengkapi angka statistik dengan analisis <b>sentimen berita makroekonomi</b> untuk
        membaca perubahan narasi dan ekspektasi risiko pasar.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

# =====================================================================
# 8. MENGAPA PENTING
# =====================================================================
st.markdown(
    '<div class="section-title">🎯 Mengapa Penting Membaca & Memantau Website Kami?</div>',
    unsafe_allow_html=True,
)

w1, w2 = st.columns(2)
with w1:
    st.markdown(
        """
    <div class="why-card">
        <div class="why-icon">⏰</div>
        <div class="why-title">Sinyal Peringatan Dini (Early Warning System)</div>
        <p class="why-text">Resesi tidak terjadi dalam semalam. Dengan memantau <b>Yield Curve</b> dan
        <b>Credit Spreads</b> sejak tahun 2000, Anda bisa mengenali tanda-tanda perlambatan ekonomi
        lebih cepat sebelum dampaknya terasa penuh.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
with w2:
    st.markdown(
        """
    <div class="why-card">
        <div class="why-icon">💼</div>
        <div class="why-title">Mendukung Keputusan Investasi & Bisnis</div>
        <p class="why-text">Memahami siklus ekonomi AS membantu investor, pelaku usaha, dan mahasiswa
        ekonomi mengatur strategi risiko portofolio maupun perencanaan keuangan secara lebih terukur.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

w3, w4 = st.columns(2)
with w3:
    st.markdown(
        """
    <div class="why-card">
        <div class="why-icon">📊</div>
        <div class="why-title">Data Riil + Sentimen Berita dalam Satu Tempat</div>
        <p class="why-text">Tidak perlu membuka banyak situs terpisah. Kami menyatukan angka makroekonomi
        kuantitatif (<b>GDP, Spread, Probabilitas</b>) dengan <b>sentimen berita</b> agar sudut pandang
        Anda lebih utuh.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
with w4:
    st.markdown(
        """
    <div class="why-card">
        <div class="why-icon">🌍</div>
        <div class="why-title">Dampak Global ke Ekonomi Indonesia</div>
        <p class="why-text">Sebagai ekonomi terbesar dunia, gejolak ekonomi AS ikut memengaruhi nilai
        tukar, suku bunga, dan arus modal global—termasuk ke pasar keuangan Indonesia.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
<div class="why-banner">
    <b>💡 Cocok untuk siapa?</b> Mahasiswa ekonomi &amp; keuangan, investor ritel, analis data pemula,
    maupun siapa saja yang ingin memahami kesehatan ekonomi AS tanpa istilah yang rumit.
</div>
""",
    unsafe_allow_html=True,
)

# =====================================================================
# 9. GRAFIK INTERAKTIF
# =====================================================================
st.markdown(
    '<div class="section-title">📈 Visualisasi Tren Historis (2000–Present)</div>',
    unsafe_allow_html=True,
)

g1, g2 = st.columns(2)

with g1:
    col_rec = first_numeric_col(df_rec)
    if df_rec is not None and date_rec is not None and col_rec is not None:
        fig_rec = px.area(
            df_rec,
            x=date_rec,
            y=col_rec,
            title="<b>Historis Probabilitas Resesi AS</b>",
            template="plotly_dark",
            color_discrete_sequence=["#b8757c"],
        )
        st.plotly_chart(style_fig(fig_rec), use_container_width=True)
    else:
        st.warning("File `recession_probability.csv` belum ditemukan atau tidak punya kolom tanggal/angka.")

with g2:
    col_y = first_numeric_col(df_yield)
    if df_yield is not None and date_yield is not None and col_y is not None:
        fig_y = px.line(
            df_yield,
            x=date_yield,
            y=col_y,
            title="<b>Yield Curve Spread (Inversi &lt; 0 = Waspada)</b>",
            template="plotly_dark",
            color_discrete_sequence=["#829487"],
        )
        fig_y.add_hline(
            y=0, line_dash="dash", line_color="#b99a68", annotation_text="Batas Inversi (0%)"
        )
        st.plotly_chart(style_fig(fig_y), use_container_width=True)
    else:
        st.warning("File `yield_curve.csv` belum ditemukan atau tidak punya kolom tanggal/angka.")

# =====================================================================
# 10. STATUS DATASET
# =====================================================================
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
        "Status": "✅ Terhubung" if df is not None else "❌ Tidak Ditemukan",
    }
    for fname, desc, df in dataset_info
]
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.caption(
    "© 2026 Proyek Kelompok E | US Recession Probability Tracker (2000–Present) • Dibuat dengan Streamlit & Plotly"
)