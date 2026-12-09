#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""
Halaman 2 (Eksplorasi & Visualisasi Data) - Analisis 10.000 Kreator TikTok
"""

import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(
    layout="wide",
    page_title="Eksplorasi Data - 10k Kreator TikTok"
)

FILE_PATH = "tiktok_creators.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(FILE_PATH)
    # Menambahkan kolom label teks agar lebih mudah dibaca pada grafik & filter
    df["status_viral"] = df["blew_up"].map({1: "Viral (Blew Up)", 0: "Tidak Viral"})
    return df

df = load_data()

# ==========================================
# HEADER HALAMAN
# ==========================================
st.title("Eksplorasi & Analisis Data Kreator TikTok")
st.caption("Analisis interaktif berbasis dataset tiktok_creators.csv (10.000 Kreator)")

# ==========================================
# FILTER INTERAKTIF DI SIDEBAR
# ==========================================
st.sidebar.header("Filter Data Eksplorasi")

# Filter Niche
semua_niche = sorted(df["niche"].unique().tolist())
pilih_niche = st.sidebar.multiselect(
    "Pilih Kategori Konten (Niche):",
    options=semua_niche,
    default=semua_niche
)

# Filter Negara
semua_negara = sorted(df["country"].unique().tolist())
pilih_negara = st.sidebar.multiselect(
    "Pilih Negara (Country):",
    options=semua_negara,
    default=semua_negara
)

# Filter Status Viral
pilih_status = st.sidebar.radio(
    "Status Kreator:",
    options=["Semua Kreator", "Viral (Blew Up)", "Tidak Viral"],
    index=0
)

# Menerapkan Filter ke DataFrame
df_filtered = df[
    (df["niche"].isin(pilih_niche)) &
    (df["country"].isin(pilih_negara))
]

if pilih_status != "Semua Kreator":
    df_filtered = df_filtered[df_filtered["status_viral"] == pilih_status]

# ==========================================
# RINGKASAN METRIK DINAMIS (SESUAI FILTER)
# ==========================================
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

total_data = len(df_filtered)
persen_viral = (df_filtered["blew_up"].mean() * 100) if total_data > 0 else 0
rata_views = df_filtered["avg_views_k"].mean() if total_data > 0 else 0
rata_hook = df_filtered["hook_3s_retention_pct"].mean() if total_data > 0 else 0

with col1:
    st.metric("Jumlah Kreator Terpilih", f"{total_data:,} Akun")
with col2:
    st.metric("Persentase Viral (Blew Up)", f"{persen_viral:.2f}%")
with col3:
    st.metric("Rata-rata Views", f"{rata_views:,.1f}K")
with col4:
    st.metric("Rata-rata Retensi 3 Detik", f"{rata_hook:.2f}%")

st.markdown("---")

# ==========================================
# TABS UNTUK TABEL DATA & VISUALISASI
# ==========================================
tab1, tab2, tab3 = st.tabs([
    "Tinjauan Dataset & Statistik",
    "Analisis Niche & Negara",
    "Faktor Penentu Viralitas"
])

# --- TAB 1: TABEL & STATISTIK DESKRIPTIF ---
with tab1:
    st.subheader("Pratinjau Data Kreator (tiktok_creators.csv)")
    st.write("Gunakan filter di panel kiri untuk menyaring data secara langsung.")
    
    # Menampilkan dataframe (mempertahankan fungsi st.dataframe/st.write)
    st.dataframe(df_filtered.drop(columns=["status_viral"]), use_container_width=True, height=350)
    
    st.subheader("Statistik Deskriptif Variabel Numerik")
    st.dataframe(df_filtered.describe().T, use_container_width=True)

# --- TAB 2: ANALISIS NICHE & NEGARA ---
with tab2:
    st.subheader("Performa Berdasarkan Kategori Konten (Niche) & Negara")
    
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        # Grafik Jumlah Kreator Viral vs Tidak Viral per Niche
        niche_summary = df_filtered.groupby(["niche", "status_viral"]).size().reset_index(name="jumlah")
        fig_niche = px.bar(
            niche_summary,
            x="niche",
            y="jumlah",
            color="status_viral",
            title="Distribusi Kreator Berdasarkan Niche & Status Viral",
            labels={"niche": "Kategori Konten (Niche)", "jumlah": "Jumlah Kreator", "status_viral": "Status"},
            color_discrete_map={"Viral (Blew Up)": "#00f2fe", "Tidak Viral": "#3a3f4b"},
            barmode="group"
        )
        fig_niche.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_niche, use_container_width=True)
        
    with col_g2:
        # Grafik Rata-rata Pertumbuhan Followers per Negara
        country_summary = df_filtered.groupby("country", as_index=False)["follower_growth_pct_90d"].mean().sort_values(by="follower_growth_pct_90d", ascending=True)
        fig_country = px.bar(
            country_summary,
            x="follower_growth_pct_90d",
            y="country",
            orientation="h",
            title="Rata-rata Pertumbuhan Followers (90 Hari) per Negara (%)",
            labels={"follower_growth_pct_90d": "Pertumbuhan Followers (%)", "country": "Negara"},
            color="follower_growth_pct_90d",
            color_continuous_scale="Teal"
        )
        st.plotly_chart(fig_country, use_container_width=True)

# --- TAB 3: FAKTOR PENENTU VIRALITAS ---
with tab3:
    st.subheader("Perbandingan Perilaku Konten: Kreator Viral vs Tidak Viral")
    
    col_f1, col_f2 = st.columns(2)
    
    with col_f1:
        # Boxplot Hook 3 Detik vs Status Viral
        fig_hook = px.box(
            df_filtered,
            x="status_viral",
            y="hook_3s_retention_pct",
            color="status_viral",
            title="Pengaruh Retensi 3 Detik Awal (Hook) Terhadap Viralitas",
            labels={"status_viral": "Status Akun", "hook_3s_retention_pct": "Retensi 3 Detik (%)"},
            color_discrete_map={"Viral (Blew Up)": "#00f2fe", "Tidak Viral": "#6c757d"}
        )
        st.plotly_chart(fig_hook, use_container_width=True)
        
    with col_f2:
        # Boxplot Frekuensi Posting per Minggu vs Status Viral
        fig_post = px.box(
            df_filtered,
            x="status_viral",
            y="posts_per_week",
            color="status_viral",
            title="Pengaruh Konsistensi Posting per Minggu Terhadap Viralitas",
            labels={"status_viral": "Status Akun", "posts_per_week": "Jumlah Postingan / Minggu"},
            color_discrete_map={"Viral (Blew Up)": "#00f2fe", "Tidak Viral": "#6c757d"}
        )
        st.plotly_chart(fig_post, use_container_width=True)

    # Scatter Plot Interaktif: Retensi Hook vs Rata-rata Views
    st.subheader("Korelasi Retensi 3 Detik, Shares, dan Rata-rata Views")
    fig_scatter = px.scatter(
        df_filtered.sample(min(1500, len(df_filtered)), random_state=42) if len(df_filtered) > 0 else df_filtered,
        x="hook_3s_retention_pct",
        y="shares_per_1k_views",
        color="status_viral",
        size="posts_per_week",
        hover_data=["handle", "niche", "followers_k", "avg_views_k"],
        title="Hubungan Hook 3 Detik (%) dan Shares per 1K Views (Sampel Maks. 1.500 Titik)",
        labels={
            "hook_3s_retention_pct": "Retensi 3 Detik (%)",
            "shares_per_1k_views": "Shares per 1.000 Views",
            "status_viral": "Status Akun"
        },
        color_discrete_map={"Viral (Blew Up)": "#ff0050", "Tidak Viral": "#8c96a5"},
        opacity=0.75
    )
    st.plotly_chart(fig_scatter, use_container_width=True)