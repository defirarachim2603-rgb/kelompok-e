#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:36
# Distributed under terms of the MIT license.

"""
Halaman 3 (Visualisasi Mendalam & Pola Algoritma) - Analisis 10.000 Kreator TikTok
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    layout="wide",
    page_title="Visualisasi & Pola - 10k Kreator TikTok"
)

FILE_PATH = "tiktok_creators.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(FILE_PATH)
    df["status_viral"] = df["blew_up"].map({1: "Viral (Blew Up)", 0: "Tidak Viral"})
    df["status_verifikasi"] = df["is_verified"].map({1: "Terverifikasi", 0: "Belum Verifikasi"})
    
    bins = [0, 15, 30, 60, 120]
    labels = ["Sangat Singkat (<15 dtk)", "Singkat (15-30 dtk)", "Menengah (31-60 dtk)", "Panjang (>60 dtk)"]
    df["kategori_durasi"] = pd.cut(df["avg_video_sec"], bins=bins, labels=labels)
    return df

df = load_data()

# ==========================================
# HEADER HALAMAN
# ==========================================
st.title("Visualisasi Mendalam: Anatomi Kreator Viral")
st.caption("Analisis visual hubungan antarvariabel, pola perilaku konten, dan faktor pendorong algoritma FYP.")

st.markdown("---")

# ==========================================
# BAGIAN 1: RADAR CHART & HEATMAP KORELASI
# ==========================================
col_radar, col_heatmap = st.columns([1, 1.2])

with col_radar:
    st.subheader("Profil DNA: Kreator Viral vs Tidak Viral")
    st.write("Perbandingan rata-rata indikator performa utama (dinormalisasi ke skala 0–100):")
    
    fitur_radar = [
        "hook_3s_retention_pct",
        "trending_audio_pct",
        "captioned_pct",
        "posts_per_week",
        "shares_per_1k_views",
        "comments_per_1k_views"
    ]
    label_radar = [
        "Retensi 3 Detik (%)",
        "Audio Tren (%)",
        "Penggunaan Subtitle (%)",
        "Posting / Minggu",
        "Shares / 1K Views",
        "Komentar / 1K Views"
    ]
    
    df_norm = df[fitur_radar].copy()
    for col in fitur_radar:
        df_norm[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min()) * 100
    df_norm["status_viral"] = df["status_viral"]
    
    mean_viral = df_norm[df_norm["status_viral"] == "Viral (Blew Up)"][fitur_radar].mean().tolist()
    mean_non = df_norm[df_norm["status_viral"] == "Tidak Viral"][fitur_radar].mean().tolist()
    
    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=mean_viral + [mean_viral[0]],
        theta=label_radar + [label_radar[0]],
        fill="toself",
        name="Viral (Blew Up)",
        line_color="#ff0050"
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=mean_non + [mean_non[0]],
        theta=label_radar + [label_radar[0]],
        fill="toself",
        name="Tidak Viral",
        line_color="#00f2fe"
    ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=True,
        height=430,
        margin=dict(l=40, r=40, t=30, b=30)
    )
    st.plotly_chart(fig_radar, use_container_width=True)

with col_heatmap:
    st.subheader("Peta Korelasi Antarvariabel Utama")
    st.write("Menunjukkan kekuatan hubungan linier antarfitur terhadap status viralitas (`blew_up`):")
    
    kolom_korelasi = [
        "blew_up", "hook_3s_retention_pct", "posts_per_week",
        "shares_per_1k_views", "comments_per_1k_views",
        "trending_audio_pct", "avg_video_sec", "followers_k",
        "collabs_last_90d", "lives_per_month"
    ]
    corr_matrix = df[kolom_korelasi].corr().round(2)
    
    fig_heatmap = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        labels=dict(color="Korelasi")
    )
    fig_heatmap.update_layout(
        height=430,
        margin=dict(l=20, r=20, t=30, b=20)
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)

st.markdown("---")

# ==========================================
# BAGIAN 2: ANALISIS STRATEGI KONTEN (INTERAKTIF)
# ==========================================
st.subheader("Eksplorasi Strategi Konten & Peluang Viral")

pilih_analisis = st.selectbox(
    "Pilih Sudut Pandang Visualisasi Strategi:",
    [
        "1. Durasi Video Optimal vs Tingkat Keberhasilan Viral",
        "2. Dampak Kolaborasi (Collabs) & Live Streaming terhadap Pertumbuhan Followers",
        "3. Perbandingan Peluang Viral Berdasarkan Niche & Status Verifikasi"
    ]
)

if pilih_analisis.startswith("1."):
    col_a, col_b = st.columns([1.5, 1])
    with col_a:
        durasi_stats = df.groupby("kategori_durasi", observed=False).agg(
            tingkat_viral=("blew_up", lambda x: x.mean() * 100),
            rata_views=("avg_views_k", "mean"),
            jumlah_akun=("creator_id", "count")
        ).reset_index()
        
        fig_durasi = px.bar(
            durasi_stats,
            x="kategori_durasi",
            y="tingkat_viral",
            text=durasi_stats["tingkat_viral"].apply(lambda x: f"{x:.2f}%"),
            color="rata_views",
            color_continuous_scale="Magenta",
            title="Persentase Kreator Viral Berdasarkan Kategori Durasi Video",
            labels={
                "kategori_durasi": "Kategori Durasi Rata-rata Video",
                "tingkat_viral": "Persentase Viral (%)",
                "rata_views": "Rata-rata Views (K)"
            }
        )
        fig_durasi.update_traces(textposition="outside")
        st.plotly_chart(fig_durasi, use_container_width=True)
        
    with col_b:
        st.info("""
        **Insight Durasi Konten:**
        * Grafik di samping memperlihatkan proporsi akun yang berhasil viral pada tiap kelompok durasi video (`avg_video_sec`).
        * Warna batang menunjukkan rata-rata penayangan (`avg_views_k`) yang dihasilkan oleh masing-masing kelompok durasi.
        """)
        st.dataframe(durasi_stats, use_container_width=True, hide_index=True)

elif pilih_analisis.startswith("2."):
    col_a, col_b = st.columns(2)
    with col_a:
        collab_stats = df.groupby("collabs_last_90d", as_index=False).agg(
            tingkat_viral=("blew_up", lambda x: x.mean() * 100),
            pertumbuhan_followers=("follower_growth_pct_90d", "mean")
        )
        fig_collab = px.line(
            collab_stats,
            x="collabs_last_90d",
            y="tingkat_viral",
            markers=True,
            title="Pengaruh Kolaborasi (90 Hari) Terhadap Peluang Viral (%)",
            labels={
                "collabs_last_90d": "Jumlah Kolaborasi dalam 90 Hari",
                "tingkat_viral": "Persentase Kreator Viral (%)"
            }
        )
        fig_collab.update_traces(line_color="#ff0050", line_width=3, marker_size=9)
        st.plotly_chart(fig_collab, use_container_width=True)
        
    with col_b:
        live_stats = df.groupby("lives_per_month", as_index=False).agg(
            pertumbuhan_followers=("follower_growth_pct_90d", "mean"),
            rata_komentar=("comments_per_1k_views", "mean")
        )
        fig_live = px.bar(
            live_stats,
            x="lives_per_month",
            y="pertumbuhan_followers",
            title="Rata-rata Pertumbuhan Followers (%) Berdasarkan Frekuensi Live / Bulan",
            labels={
                "lives_per_month": "Frekuensi Live per Bulan",
                "pertumbuhan_followers": "Rata-rata Pertumbuhan Followers 90 Hari (%)"
            },
            color="pertumbuhan_followers",
            color_continuous_scale="Teal"
        )
        st.plotly_chart(fig_live, use_container_width=True)

else:
    niche_verif = df.groupby(["niche", "status_verifikasi"], as_index=False).agg(
        tingkat_viral=("blew_up", lambda x: x.mean() * 100),
        rata_views=("avg_views_k", "mean")
    )
    fig_sunburst = px.treemap(
        niche_verif,
        path=["status_verifikasi", "niche"],
        values="rata_views",
        color="tingkat_viral",
        color_continuous_scale="RdYlGn",
        title="Peta Hierarki Performa: Status Verifikasi & Niche",
        labels={"tingkat_viral": "Tingkat Viral (%)", "rata_views": "Rata-rata Views (K)"}
    )
    st.plotly_chart(fig_sunburst, use_container_width=True)

st.markdown("---")
st.caption("Sumber Data: tiktok_creators.csv (10.000 Kreator) | Visualisasi Interaktif dengan Plotly & Streamlit")