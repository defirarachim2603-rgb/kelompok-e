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
from io import BytesIO
import base64

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Cek Peluang Resesi AS",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - DESAIN KEUANGAN MODERN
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
    margin-bottom: 22px;
}

.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 20px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.06);
    min-height: 140px;
}

.kpi-label {
    color: #64748b;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-value {
    font-family: Manrope;
    font-size: 29px;
    font-weight: 800;
    color: #172554;
    margin-top: 10px;
}

.kpi-note {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 4px;
}

.info-card {
    background: white;
    border-radius: 20px;
    padding: 23px;
    border: 1px solid #e5edfa;
    box-shadow: 0 8px 25px rgba(30,64,175,.05);
    min-height: 190px;
}

.info-card h3 {
    color: #172554;
    font-size: 17px;
    font-weight: 800;
}

.info-card p {
    color: #64748b;
    font-size: 13px;
    line-height: 1.8;
}

.info-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.why-box {
    background: linear-gradient(110deg, #e8f2ff, #f0eaff);
    border: 1px solid #dce8ff;
    padding: 26px;
    border-radius: 22px;
}

.why-box h3 {
    color: #172554;
}

.why-box p {
    color: #475569;
    line-height: 1.9;
}

.footer {
    text-align: center;
    padding: 30px;
    color: #94a3b8;
    font-size: 11px;
    line-height: 1.8;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #e5edfa;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. SIDEBAR
# ============================================================

st.sidebar.markdown("""
# 📊 KONDISI EKONOMI

### Pelacak Resesi AS

Dashboard simpel untuk mantau peluang resesi dan kondisi ekonomi Amerika Serikat.

---
""")

st.sidebar.markdown("### 📁 DATA")

st.sidebar.caption(
    "Pastikan 6 file CSV-nya ada di folder yang sama, "
    "atau bisa juga upload langsung di sini."
)

uploaded_files = st.sidebar.file_uploader(
    "Upload file CSV",
    type=["csv"],
    accept_multiple_files=True
)

# ============================================================
# 4. LOAD DATA
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

FILE_NAMES = [
    "recession_probability.csv",
    "yield_curve.csv",
    "macro_indicators.csv",
    "gdp_growth.csv",
    "credit_spreads.csv",
    "macro_news_sentiment.csv"
]

uploaded_dict = {f.name: f for f in uploaded_files} if uploaded_files else {}

@st.cache_data
def read_csv_bytes(file_bytes):
    return pd.read_csv(BytesIO(file_bytes))

def load_dataset(filename):
    if filename in uploaded_dict:
        return read_csv_bytes(uploaded_dict[filename].getvalue())

    possible_paths = [
        BASE_DIR / filename,
        BASE_DIR / "data" / filename,
        Path.cwd() / filename,
        Path.cwd() / "data" / filename
    ]

    for path in possible_paths:
        if path.exists():
            return pd.read_csv(path)

    return None

datasets = {filename: load_dataset(filename) for filename in FILE_NAMES}

rp = datasets["recession_probability.csv"]

if rp is None:
    st.error(
        "File recession_probability.csv belum ketemu nih. "
        "Coba upload lewat sidebar atau taruh di folder yang sama sama file aplikasinya."
    )
    st.stop()

# ============================================================
# 5. PERSIAPAN DATA
# ============================================================

def prepare_data(df):
    if df is None:
        return None
    df = df.copy()
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])
        df = df.sort_values("date")
    return df

rp = prepare_data(rp)
yc = prepare_data(datasets["yield_curve.csv"])
macro = prepare_data(datasets["macro_indicators.csv"])
gdp = prepare_data(datasets["gdp_growth.csv"])
credit = prepare_data(datasets["credit_spreads.csv"])
news = prepare_data(datasets["macro_news_sentiment.csv"])

if "recession_probability" not in rp.columns:
    st.error("Kolom recession_probability nggak ada di dataset.")
    st.stop()

rp["recession_probability"] = pd.to_numeric(
    rp["recession_probability"], errors="coerce"
)

valid_rp = rp.dropna(subset=["recession_probability"])

if valid_rp.empty:
    st.error("Belum ada data probabilitas resesi yang bisa dibaca.")
    st.stop()

latest = valid_rp.iloc[-1]
latest_date = latest["date"]
probability = float(latest["recession_probability"])
raw_risk_tier = str(latest.get("risk_tier", "Not Available")).title()

risk_tier_map = {
    "Low": "Rendah",
    "Moderate": "Sedang",
    "Elevated": "Waspada",
    "High": "Tinggi"
}
risk_tier = risk_tier_map.get(raw_risk_tier, raw_risk_tier)

historical_min = valid_rp["recession_probability"].min()
historical_max = valid_rp["recession_probability"].max()
total_observations = len(valid_rp)
start_date = valid_rp["date"].min()
end_date = valid_rp["date"].max()

# ============================================================
# 6. BAGIAN HERO (GAMBAR WALL STREET / US)
# ============================================================

def get_img_as_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

hero_img_path = None
for fname in ["hero_us.jpg", "hero_us.jpeg", "hero_us.png"]:
    for candidate in [BASE_DIR / fname, Path.cwd() / fname]:
        if candidate.exists():
            hero_img_path = candidate
            break
    if hero_img_path:
        break

if hero_img_path:
    img_b64 = get_img_as_base64(hero_img_path)
    ext = hero_img_path.suffix.lower().replace(".", "")
    mime = "jpeg" if ext in ["jpg", "jpeg"] else "png"
    hero_bg_css = f"""
    background-image:
        linear-gradient(90deg, rgba(15, 23, 42, 0.90) 0%, rgba(15, 23, 42, 0.65) 55%, rgba(15, 23, 42, 0.25) 100%),
        url("data:image/{mime};base64,{img_b64}");
    background-size: cover;
    background-position: center;
    """
else:
    hero_bg_css = "background: linear-gradient(120deg, #0f172a 0%, #1e3a8a 100%);"

st.markdown(f"""
<style>
.hero-image {{
    {hero_bg_css}
    border-radius: 28px;
    padding: 52px 48px;
    color: white;
    min-height: 340px;
    box-shadow: 0 20px 45px rgba(15, 23, 42, 0.25);
    display: flex;
    flex-direction: column;
    justify-content: center;
    position: relative;
    overflow: hidden;
}}

.hero-image .hero-label {{
    color: #93c5fd;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: 800;
}}

.hero-image h1 {{
    font-family: 'Manrope', sans-serif;
    font-size: clamp(32px, 4vw, 52px);
    line-height: 1.12;
    font-weight: 800;
    color: #ffffff;
    margin-top: 14px;
    margin-bottom: 14px;
    max-width: 720px;
    text-shadow: 0 2px 12px rgba(0, 0, 0, 0.35);
}}

.hero-image p {{
    font-size: 16px;
    line-height: 1.75;
    color: #e2e8f0;
    max-width: 650px;
}}

.hero-image .hero-pill {{
    display: inline-block;
    padding: 8px 16px;
    margin: 14px 6px 0 0;
    border-radius: 30px;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.28);
    backdrop-filter: blur(6px);
    color: white;
    font-size: 12px;
    font-weight: 600;
}}
</style>

<div class="hero-image">
    <div class="hero-label">DASHBOARD EKONOMI &nbsp; | &nbsp; AMERIKA SERIKAT</div>
    <h1>Pelacak Probabilitas<br>Resesi Amerika Serikat</h1>
    <p>Biar nggak nebak-nebak soal arah ekonomi, di sini kita lihat seberapa besar peluang resesi AS lewat data nyata—mulai dari pasar obligasi, kondisi kerja, pertumbuhan PDB, kredit, sampai sentimen berita.</p>
    <div>
        <span class="hero-pill">📈 Data 2000 – Sekarang</span>
        <span class="hero-pill">📊 Berbasis Data</span>
        <span class="hero-pill">🌎 Ekonomi AS</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ============================================================
# 7. RINGKASAN EKONOMI TERKINI
# ============================================================

st.markdown("""
<div class="section-label">KONDISI TERBARU</div>
<div class="section-title">Gambaran Singkat Saat Ini</div>
<div class="section-description">Cek cepat angka peluang resesi terbaru dan rentang risikonya selama ini.</div>
""", unsafe_allow_html=True)

def create_kpi(label, value, note, color="#172554"):
    st.markdown(f"""
<div class="kpi-card">
<div class="kpi-label">{label}</div>
<div class="kpi-value" style="color:{color}">{value}</div>
<div class="kpi-note">{note}</div>
</div>
""", unsafe_allow_html=True)

risk_colors = {
    "Low": "#16a34a",
    "Moderate": "#d97706",
    "Elevated": "#ea580c",
    "High": "#dc2626"
}

risk_color = risk_colors.get(raw_risk_tier, "#64748b")

c1, c2, c3, c4 = st.columns(4)

with c1:
    create_kpi(
        "PELUANG RESESI",
        f"{probability:.2f}%",
        "Angka terbaru dari model",
        "#2563eb"
    )

with c2:
    create_kpi(
        "LEVEL RISIKO",
        risk_tier,
        "Sesuai kategori di dataset",
        risk_color
    )

with c3:
    create_kpi(
        "REKOR TERENDAH – TERTINGGI",
        f"{historical_min:.1f}% – {historical_max:.1f}%",
        "Rentang sejarahnya",
        "#7c3aed"
    )

with c4:
    create_kpi(
        "JUMLAH DATA",
        f"{total_observations:,}",
        f"{start_date:%b %Y} – {end_date:%b %Y}",
        "#0891b2"
    )

st.caption(
    f"Data terakhir: {latest_date:%d %B %Y}. Semua angka ditarik langsung dari dataset."
)

# ============================================================
# 8. GRAFIK PROBABILITAS RESESI
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">TREN HISTORIS</div>
<div class="section-title">Naik-Turunnya Peluang Resesi AS</div>
<div class="section-description">Lihat perjalanan risiko resesi dari tahun 2000 sampai data terbaru.</div>
""", unsafe_allow_html=True)

chart = go.Figure()

chart.add_hrect(y0=0, y1=30, fillcolor="#dcfce7", opacity=0.55, line_width=0)
chart.add_hrect(y0=30, y1=50, fillcolor="#fef3c7", opacity=0.45, line_width=0)
chart.add_hrect(y0=50, y1=70, fillcolor="#ffedd5", opacity=0.45, line_width=0)
chart.add_hrect(y0=70, y1=100, fillcolor="#fee2e2", opacity=0.5, line_width=0)

chart.add_trace(
    go.Scatter(
        x=valid_rp["date"],
        y=valid_rp["recession_probability"],
        mode="lines",
        name="Peluang Resesi",
        line=dict(color="#2563eb", width=3),
        fill="tozeroy",
        fillcolor="rgba(37,99,235,0.09)",
        hovertemplate="<b>%{x|%B %Y}</b><br>Peluang: %{y:.2f}%<extra></extra>"
    )
)

chart.add_trace(
    go.Scatter(
        x=[latest_date],
        y=[probability],
        mode="markers",
        name="Posisi Terbaru",
        marker=dict(color="#f97316", size=13, line=dict(color="white", width=2))
    )
)

chart.update_layout(
    height=430,
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(family="DM Sans", color="#475569"),
    margin=dict(l=20, r=20, t=35, b=20),
    xaxis=dict(title="Tahun", showgrid=False),
    yaxis=dict(title="Peluang Resesi (%)", range=[0, 100], gridcolor="#e9eff8"),
    legend=dict(orientation="h", y=1.12),
    hovermode="x unified"
)

st.plotly_chart(chart, use_container_width=True, config={"displayModeBar": False})

st.caption(
    "Info: Warna latar hijau-kuning-oranye-merah cuma buat bantu lihat level risiko secara visual aja, "
    "bukan patokan resmi resesi."
)

# ============================================================
# 9. APA SAJA YANG KITA CEK?
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">YANG KITA PANTAU</div>
<div class="section-title">6 Hal Utama yang Dilihat</div>
<div class="section-description">Resesi nggak bisa dinilai dari satu angka doang. Makanya kita gabungin 6 sisi ekonomi ini.</div>
""", unsafe_allow_html=True)

features = [
    ("📉", "Yield Curve", "Melihat selisih bunga obligasi AS jangka panjang dan pendek. Kalau terbalik (inversi), biasanya jadi tanda peringatan dini."),
    ("👥", "Pasar Kerja", "Cek angka pengangguran, klaim bantuan pengangguran, sampai indikator Sahm Rule buat lihat kesehatan lapangan kerja."),
    ("🏭", "Indikator Makro", "Mantau inflasi, belanja masyarakat, sentimen konsumen, produksi industri, dan peredaran uang (M2)."),
    ("📊", "Pertumbuhan PDB (GDP)", "Lihat ekonomi AS lagi tumbuh atau justru melambat/kontraksi setiap kuartalnya."),
    ("💳", "Spread Kredit", "Cek selisih bunga obligasi perusahaan buat tahu apakah pasar kredit lagi santai atau lagi tegang."),
    ("📰", "Sentimen Berita", "Melihat nada berita ekonomi terbaru—apakah lebih banyak berita soal kekhawatiran resesi atau sinyal pemulihan.")
]

cols = st.columns(3)

for i, (icon, title, description) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
<div class="info-card">
<div class="info-icon">{icon}</div>
<h3>{title}</h3>
<p>{description}</p>
</div>
""", unsafe_allow_html=True)
    if i % 3 == 2:
        st.write("")

# ============================================================
# 10. ANGKA DI BALIK PELUANG
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">ANGKA KUNCI</div>
<div class="section-title">Indikator di Balik Angka Tadi</div>
<div class="section-description">Beberapa data penting dari posisi terbaru di dataset kita.</div>
""", unsafe_allow_html=True)

def metric_from_latest(column, label, suffix="", decimals=2):
    value = latest.get(column)
    if pd.isna(value):
        st.metric(label, "N/A")
    else:
        st.metric(label, f"{float(value):,.{decimals}f}{suffix}")

m1, m2, m3 = st.columns(3)
with m1:
    metric_from_latest("t10y2y", "Selisih Obligasi 10Y – 2Y", " pp")
with m2:
    metric_from_latest("t10y3m", "Selisih Obligasi 10Y – 3M", " pp")
with m3:
    metric_from_latest("gdp_growth_qoq_ann", "Pertumbuhan GDP", "%")

m4, m5, m6 = st.columns(3)
with m4:
    metric_from_latest("unemployment_rate", "Tingkat Pengangguran", "%")
with m5:
    metric_from_latest("cpi_yoy_pct", "Inflasi CPI (Tahunan)", "%")
with m6:
    metric_from_latest("consumer_sentiment", "Sentimen Konsumen", "", 1)

# ============================================================
# 11. KENAPA INI PENTING?
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">KENAPA PENTING?</div>
<div class="section-title">Kenapa Perlu Lihat Dashboard Ini?</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.3, 1])

with left:
    st.markdown("""
<div class="why-box">
<h3>Biar Nggak Kaget Pas Ekonomi Berubah.</h3>
<p>Resesi itu jarang datang tiba-tiba tanpa kode. Biasanya kelihatan duluan dari pergerakan pasar keuangan, angka pengangguran, inflasi, sampai daya beli masyarakat.</p>
<p>Di sini, semua indikator itu kita kumpulin jadi satu tempat yang rapi, jadi kita bisa lihat trennya dari tahun 2000 sampai sekarang tanpa ribet buka banyak file.</p>
<p><b>Apa aja enaknya pakai website ini?</b></p>
<p>✓ Bisa bandingin sejarah ekonomi dari tahun 2000.<br>
✓ Semua indikator penting kumpul di satu layar.<br>
✓ Grafiknya interaktif, tinggal arahin kursor aja.<br>
✓ Lebih gampang nangkep sinyal awal perlambatan ekonomi.<br>
✓ Cocok banget buat bahan belajar, tugas, atau diskusi.</p>
</div>
""", unsafe_allow_html=True)

with right:
    st.markdown("""
<div class="info-card" style="min-height:100%;">
<div class="info-icon">🌎</div>
<h3>Kenapa Harus AS?</h3>
<p>Ekonomi Amerika Serikat punya pengaruh gede banget ke keuangan dunia.</p>
<p>Kalau ekonomi AS lagi lesu, efeknya biasanya ikut terasa ke perdagangan global, pasar saham, arus investasi, sampai kepercayaan pasar di banyak negara.</p>
<p>Makanya, mantau risiko resesi AS itu berguna banget—nggak cuma buat ekonom, tapi juga buat mahasiswa, pebisnis, dan investor.</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 12. RINGKASAN SENTIMEN BERITA
# ============================================================

if news is not None and "sentiment_cat" in news.columns:
    st.write("")
    st.write("")

    st.markdown("""
<div class="section-label">BERITA EKONOMI</div>
<div class="section-title">Suasana Berita Ekonomi Terbaru</div>
<div class="section-description">Perbandingan nada berita (positif, netral, negatif) yang ada di dataset kita.</div>
""", unsafe_allow_html=True)

    sentiment_counts = (
        news["sentiment_cat"]
        .fillna("Unknown")
        .astype(str)
        .str.title()
        .value_counts()
        .reset_index()
    )
    sentiment_counts.columns = ["Sentimen", "Artikel"]

    fig_sentiment = px.pie(
        sentiment_counts,
        names="Sentimen",
        values="Artikel",
        hole=0.60,
        color_discrete_sequence=["#2563eb", "#8b5cf6", "#06b6d4", "#f59e0b", "#94a3b8"]
    )
    fig_sentiment.update_layout(
        height=330,
        paper_bgcolor="white",
        font=dict(family="DM Sans"),
        legend_title_text="Sentimen Berita"
    )
    st.plotly_chart(fig_sentiment, use_container_width=True)

    if "title" in news.columns:
        st.markdown("#### 5 Berita Ekonomi Teratas")
        display_cols = [c for c in ["date", "source", "title", "sentiment_cat"] if c in news.columns]
        recent_news = news.sort_values("date", ascending=False).head(5)
        st.dataframe(recent_news[display_cols], use_container_width=True, hide_index=True)

# ============================================================
# 13. DAFTAR DATASET
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="section-label">DATA YANG DIPAKAI</div>
<div class="section-title">Daftar Dataset Kita</div>
<div class="section-description">Ini 6 file data yang dipakai buat nampilin semua grafik di dashboard.</div>
""", unsafe_allow_html=True)

data_summary = []
for filename, df in datasets.items():
    if df is not None:
        data_summary.append({
            "Nama File": filename,
            "Jumlah Baris": f"{len(df):,}",
            "Status": "Siap dipakai"
        })
    else:
        data_summary.append({
            "Nama File": filename,
            "Jumlah Baris": "-",
            "Status": "Belum di-upload"
        })

st.dataframe(pd.DataFrame(data_summary), use_container_width=True, hide_index=True)

# ============================================================
# 14. CATATAN PENTING
# ============================================================

st.write("")
st.write("")

st.markdown("""
<div class="why-box">
<h3>⚠️ Catatan Kecil (Disclaimer)</h3>
<p>Website ini dibuat untuk keperluan belajar, analisis, dan tugas kuliah. Angka peluang resesi di sini dihitung berdasarkan data dan model yang tersedia di dataset.</p>
<p>Jadi, jangan dianggap sebagai ramalan pasti soal masa depan ya—karena data ekonomi juga bisa direvisi atau berubah sewaktu-waktu.</p>
<p>Dashboard ini bukan ajakan atau saran untuk beli/jual aset investasi.</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 15. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>PELACAK PROBABILITAS RESESI AS</b><br>
Baca Arah Ekonomi Lewat Data.<br><br>
Analisis Historis | 2000 – Sekarang<br>
Dibuat dengan Python, Streamlit, Pandas & Plotly
</div>
""", unsafe_allow_html=True)