#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Kelompok E <anung@trisakti.ac.id>
# 2026-12-18 08:35
# Distributed under terms of the MIT license.

import streamlit as st
import pandas as pd
from pathlib import Path

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Eksplorasi Data | Pelacak Resesi AS",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS - KONSEP WARNA SAMA, FOKUS TABEL & DATA HUB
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

/* HERO COMPACT MODERN (TANPA GAMBAR) */
.hero-data {
    background:
        radial-gradient(circle at 90% 15%, rgba(139,92,246,.48), transparent 35%),
        radial-gradient(circle at 12% 85%, rgba(56,189,248,.28), transparent 32%),
        linear-gradient(120deg, #102c70 0%, #2563eb 58%, #7161d9 100%);
    border-radius: 26px;
    padding: 36px 42px;
    color: white;
    box-shadow: 0 18px 42px rgba(37,99,235,.20);
    position: relative;
    overflow: hidden;
    margin-bottom: 24px;
}

.hero-data:after {
    content: "DATA";
    position: absolute;
    right: 30px;
    bottom: -44px;
    font-family: Manrope;
    font-weight: 800;
    font-size: 150px;
    color: rgba(255,255,255,.07);
    letter-spacing: 6px;
}

.hero-label {
    color: #bfdbfe;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 800;
}

.hero-data h1 {
    font-family: Manrope;
    font-size: clamp(28px, 3.6vw, 44px);
    line-height: 1.15;
    font-weight: 800;
    color: white;
    margin: 12px 0 10px 0;
}

.hero-data p {
    font-size: 15px;
    line-height: 1.7;
    color: #e0ecff;
    max-width: 780px;
    margin: 0;
}

.hero-pill {
    display: inline-block;
    padding: 7px 14px;
    margin: 16px 8px 0 0;
    border-radius: 30px;
    background: rgba(255,255,255,.15);
    border: 1px solid rgba(255,255,255,.28);
    color: white;
    font-size: 12px;
    font-weight: 600;
}

/* SECTION HEADER */
.section-label {
    color: #2563eb;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 4px;
    text-transform: uppercase;
}

.section-title {
    color: #172554;
    font-family: Manrope;
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 12px;
}

/* KARTU KPI BERGARIS AKSEN */
.kpi-card {
    background: white;
    padding: 18px 20px;
    border-radius: 18px;
    border: 1px solid #e5edfa;
    border-top: 4px solid #2563eb;
    box-shadow: 0 8px 24px rgba(30,64,175,.06);
    min-height: 120px;
}
.kpi-card.purple { border-top-color: #7c3aed; }
.kpi-card.cyan   { border-top-color: #0891b2; }
.kpi-card.amber  { border-top-color: #d97706; }

.kpi-label {
    color: #64748b;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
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
    font-size: 11.5px;
    margin-top: 4px;
}

/* KARTU DESKRIPSI DATASET */
.meta-box {
    background: linear-gradient(110deg, #e8f2ff, #f2edff);
    border: 1px solid #dbeafe;
    border-left: 5px solid #2563eb;
    padding: 16px 20px;
    border-radius: 14px;
    margin: 12px 0 18px 0;
}
.meta-box b {
    color: #172554;
    font-size: 14px;
}
.meta-box p {
    color: #475569;
    font-size: 13.5px;
    line-height: 1.6;
    margin: 4px 0 0 0;
}

/* FOOTER */
.footer {
    text-align: center;
    padding: 30px;
    color: #94a3b8;
    font-size: 11px;
    line-height: 1.8;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. LOAD DATASET
# ============================================================

BASE_DIR = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()

DATASETS = {
    "📉 Probabilitas Resesi": {
        "files": ["recession_probability.csv", "recession_probability_2.csv"],
        "desc": "Data utama probabilitas resesi AS beserta skor risiko dari masing-masing indikator pendukung.",
        "frekuensi": "Bulanan"
    },
    "📐 Yield Curve": {
        "files": ["yield_curve.csv", "yield_curve_2.csv"],
        "desc": "Imbal hasil obligasi pemerintah AS berbagai tenor (3M–30Y) dan selisihnya (10Y–2Y & 10Y–3M).",
        "frekuensi": "Bulanan"
    },
    "💳 Credit Spreads": {
        "files": ["credit_spreads.csv", "credit_spreads_2.csv"],
        "desc": "Selisih imbal hasil obligasi korporasi (BAA, AAA, HY, IG) terhadap obligasi pemerintah AS.",
        "frekuensi": "Bulanan"
    },
    "📈 Pertumbuhan GDP": {
        "files": ["gdp_growth.csv", "gdp_growth_2.csv"],
        "desc": "Pertumbuhan ekonomi riil AS per kuartal beserta penanda resesi teknis.",
        "frekuensi": "Kuartalan"
    },
    "🌐 Indikator Makro": {
        "files": ["macro_indicators.csv", "macro_indicators_2.csv"],
        "desc": "Indikator ekonomi makro pendukung seperti pengangguran, inflasi (CPI/PCE), sentimen konsumen, dan M2.",
        "frekuensi": "Bulanan"
    },
    "📰 Sentimen Berita Makro": {
        "files": ["macro_news_sentiment.csv", "macro_news_sentiment_2.csv"],
        "desc": "Kumpulan berita makroekonomi dan skor/kategori sentimennya.",
        "frekuensi": "Event / Harian"
    }
}

@st.cache_data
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
                return df, name
    return None, candidate_names[0]

loaded = {}
for label, info in DATASETS.items():
    df_tmp, fname = load_dataset(info["files"])
    loaded[label] = {"df": df_tmp, "file": fname, "desc": info["desc"], "frekuensi": info["frekuensi"]}

# ============================================================
# 4. SIDEBAR FILTER
# ============================================================

st.sidebar.markdown("""
# 📊 KONDISI EKONOMI

### Eksplorasi Data

Fokus pada **tabel data mentah, filter interaktif, statistik ringkasan, dan pemeriksaan kualitas data** dari 6 dataset utama.

---
""")

selected_label = st.sidebar.selectbox("📂 Pilih Dataset Aktif:", list(DATASETS.keys()))
active = loaded[selected_label]
df = active["df"]

# ============================================================
# 5. HERO SECTION (TANPA GAMBAR, DESAIN BERSIH & MODERN)
# ============================================================

total_files_ok = sum(1 for v in loaded.values() if v["df"] is not None)
total_all_rows = sum(len(v["df"]) for v in loaded.values() if v["df"] is not None)

st.markdown(f"""
<div class="hero-data">
    <div class="hero-label">PUSAT DATA &amp; TABEL INTERAKTIF &nbsp; | &nbsp; PAGE 2</div>
    <h1>Eksplorasi Dataset<br>Ekonomi Makro AS</h1>
    <p>Telusuri seluruh data sumber secara transparan—mulai dari katalog 6 dataset, filter periode &amp; kata kunci, statistik deskriptif, hingga audit kualitas kolom dalam tampilan tabel modern.</p>
    <span class="hero-pill">🗂️ {total_files_ok} / {len(DATASETS)} Dataset Aktif</span>
    <span class="hero-pill">🧾 {total_all_rows:,} Total Baris</span>
    <span class="hero-pill">⬇️ Ekspor CSV Siap Pakai</span>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 6. KATALOG RINGKAS SEMUA DATASET (TABEL OVERVIEW)
# ============================================================

st.markdown('<div class="section-label">KATALOG SUMBER</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Ringkasan 6 Dataset Utama</div>', unsafe_allow_html=True)

catalog_rows = []
for label, item in loaded.items():
    d = item["df"]
    if d is not None:
        tgl_range = (
            f"{d['date'].min():%Y-%m} s/d {d['date'].max():%Y-%m}"
            if "date" in d.columns and not d["date"].isna().all()
            else "-"
        )
        miss = int(d.isna().sum().sum())
        catalog_rows.append({
            "Dataset": label,
            "Nama File": item["file"],
            "Frekuensi": item["frekuensi"],
            "Rentang Waktu": tgl_range,
            "Baris": len(d),
            "Kolom": len(d.columns),
            "Nilai Kosong": miss,
            "Status": "✅ Siap"
        })
    else:
        catalog_rows.append({
            "Dataset": label,
            "Nama File": item["file"],
            "Frekuensi": item["frekuensi"],
            "Rentang Waktu": "-",
            "Baris": 0,
            "Kolom": 0,
            "Nilai Kosong": 0,
            "Status": "❌ Tidak Ada"
        })

st.dataframe(pd.DataFrame(catalog_rows), use_container_width=True, hide_index=True)

st.write("")

# ============================================================
# 7. DETAIL DATASET AKTIF
# ============================================================

if df is None:
    st.error(f"File **`{active['file']}`** belum ditemukan di folder proyek.")
    st.stop()

st.markdown(f"""
<div class="meta-box">
    <b>📌 Dataset Aktif: {selected_label} &nbsp;({active['file']})</b>
    <p>{active['desc']} &nbsp;|&nbsp; Frekuensi: <b>{active['frekuensi']}</b></p>
</div>
""", unsafe_allow_html=True)

# Filter Tahun & Pencarian di Area Utama
df_view = df.copy()
f1, f2, f3 = st.columns([2, 2, 1])

with f1:
    if "date" in df.columns and df["date"].notna().any():
        min_y = int(df["date"].dt.year.min())
        max_y = int(df["date"].dt.year.max())
        yr = st.slider("🗓️ Filter Rentang Tahun:", min_value=min_y, max_value=max_y, value=(min_y, max_y))
        df_view = df_view[(df_view["date"].dt.year >= yr[0]) & (df_view["date"].dt.year <= yr[1])].copy()
    else:
        st.info("Dataset ini tidak memiliki kolom `date` untuk filter tahun.")

with f2:
    keyword = st.text_input("🔍 Cari kata kunci di dalam tabel:", placeholder="Contoh: 2020, negative, inflation...")
    if keyword.strip():
        mask = df_view.astype(str).apply(lambda col: col.str.contains(keyword, case=False, na=False)).any(axis=1)
        df_view = df_view[mask].copy()

with f3:
    st.write("")
    st.write("")
    st.download_button(
        label="⬇️ Unduh CSV",
        data=df_view.to_csv(index=False).encode("utf-8"),
        file_name=f"filtered_{active['file']}",
        mime="text/csv",
        use_container_width=True
    )

# 4 KPI Kualitas & Ukuran Data
rows_n = len(df_view)
cols_n = len(df_view.columns)
num_cols = df_view.select_dtypes(include="number").columns.tolist()
null_n = int(df_view.isna().sum().sum())
completeness = ((rows_n * cols_n - null_n) / (rows_n * cols_n) * 100) if (rows_n * cols_n) > 0 else 0

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Baris Ditampilkan</div>
        <div class="kpi-value" style="color:#2563eb">{rows_n:,}</div>
        <div class="kpi-note">Dari {len(df):,} total baris</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card purple">
        <div class="kpi-label">Jumlah Kolom</div>
        <div class="kpi-value" style="color:#7c3aed">{cols_n}</div>
        <div class="kpi-note">{len(num_cols)} numerik • {cols_n - len(num_cols)} teks/tanggal</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card cyan">
        <div class="kpi-label">Kelengkapan Data</div>
        <div class="kpi-value" style="color:#0891b2">{completeness:.1f}%</div>
        <div class="kpi-note">Persentase sel terisi valid</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card amber">
        <div class="kpi-label">Nilai Kosong (Null)</div>
        <div class="kpi-value" style="color:#d97706">{null_n:,}</div>
        <div class="kpi-note">Pada hasil filter saat ini</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ============================================================
# 8. TAB FOKUS TABEL & DATA
# ============================================================

tab_tabel, tab_stat, tab_audit = st.tabs([
    "📄 Tabel Data Lengkap",
    "📊 Statistik Deskriptif",
    "🧪 Audit Kualitas Kolom"
])

with tab_tabel:
    c_opt1, c_opt2 = st.columns([2, 1])
    with c_opt1:
        selected_cols = st.multiselect(
            "Pilih kolom yang ingin ditampilkan:",
            options=df_view.columns.tolist(),
            default=df_view.columns.tolist()
        )
    with c_opt2:
        sort_order = st.radio(
            "Urutan tampilan:",
            ["Terbaru di Atas", "Terlama di Atas"],
            horizontal=True
        )

    if selected_cols:
        table_df = df_view[selected_cols].copy()
        if "date" in table_df.columns:
            table_df = table_df.sort_values("date", ascending=(sort_order == "Terlama di Atas"))
        elif sort_order == "Terbaru di Atas":
            table_df = table_df.iloc[::-1]

        st.dataframe(table_df, use_container_width=True, height=460, hide_index=True)
        st.caption(f"Menampilkan **{len(table_df):,} baris** dan **{len(selected_cols)} kolom**.")
    else:
        st.warning("Pilih minimal 1 kolom untuk menampilkan tabel.")

with tab_stat:
    if num_cols:
        st.markdown("#### Ringkasan Statistik Kolom Numerik")
        desc = df_view[num_cols].describe().T
        desc.columns = ["Jumlah Valid", "Rata-rata (Mean)", "Std. Deviasi", "Minimum", "Q1 (25%)", "Median (50%)", "Q3 (75%)", "Maksimum"]
        desc.index.name = "Nama Kolom"
        st.dataframe(
            desc.style.format("{:,.4f}").background_gradient(cmap="Blues", subset=["Rata-rata (Mean)", "Median (50%)"]),
            use_container_width=True
        )
    else:
        st.info("Dataset ini tidak memiliki kolom numerik untuk dihitung statistiknya.")

with tab_audit:
    st.markdown("#### Pemeriksaan Tipe Data, Nilai Kosong & Nilai Unik")
    audit_rows = []
    for col in df_view.columns:
        miss = int(df_view[col].isna().sum())
        pct = (miss / len(df_view) * 100) if len(df_view) > 0 else 0
        uniq = int(df_view[col].nunique(dropna=True))
        sample_val = df_view[col].dropna().iloc[0] if df_view[col].dropna().shape[0] > 0 else "-"
        audit_rows.append({
            "Nama Kolom": col,
            "Tipe Data": str(df_view[col].dtype),
            "Terisi": len(df_view) - miss,
            "Kosong (Null)": miss,
            "% Kosong": round(pct, 2),
            "Nilai Unik": uniq,
            "Contoh Nilai": str(sample_val)[:40],
            "Status": "✅ Bersih" if miss == 0 else "⚠️ Ada Kosong"
        })
    st.dataframe(pd.DataFrame(audit_rows), use_container_width=True, hide_index=True)

# ============================================================
# 9. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
<b>PELACAK PROBABILITAS RESESI AS</b><br>
Page 2 — Pusat Data &amp; Tabel Interaktif Ekonomi AS<br><br>
Analisis Historis | 2000 – Sekarang<br>
Dibuat dengan Python, Streamlit &amp; Pandas
</div>
""", unsafe_allow_html=True)