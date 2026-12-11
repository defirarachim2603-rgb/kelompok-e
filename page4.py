#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-21 09:22
# Distributed under terms of the MIT license.

"""
Page 4: Profile
"""

import os
import subprocess
import streamlit as st
from PIL import Image

st.set_page_config(
    layout="wide",
    page_title="Profil Tim - Analisis 10k Kreator TikTok"
)

st.title("👥 Profil Pembuat Website")
st.caption("Profil Tim Pengembang Dashboard Analisis 10.000 Kreator TikTok — Kelompok E")


st.markdown("---")

# Fungsi bantuan untuk membaca file .HEIC agar bisa tampil di browser Streamlit
def muat_foto_kelompok(nama_file):
    if not os.path.exists(nama_file):
        return None
    
    # Jika berakhiran .HEIC/.heic, konversi otomatis ke JPG sementara menggunakan sips (bawaan Mac)
    if nama_file.lower().endswith(".heic"):
        file_jpg = "photo_profile_big_data_converted.jpg"
        if not os.path.exists(file_jpg):
            try:
                subprocess.run(
                    ["sips", "-s", "format", "jpeg", nama_file, "--out", file_jpg],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            except Exception:
                pass
        if os.path.exists(file_jpg):
            return Image.open(file_jpg)
    
    return Image.open(nama_file)

# ==========================================
# TATA LETAK FOTO & PROFIL KELOMPOK
# ==========================================
col_foto, col_profil = st.columns([1.1, 1.3], gap="large")

with col_foto:
    st.subheader("Foto Tim Penyusun")
    foto = muat_foto_kelompok("photo profile big data.HEIC")
    if foto is not None:
        st.image(
            foto,
            caption="Tim Penyusun — Kelompok E",
            use_container_width=True
        )
    else:
        st.warning("File foto 'photo profile big data.HEIC' belum ditemukan di folder proyek JupyterLab Anda.")

with col_profil:
    st.subheader("Anggota Kelompok")
    st.write(
        "Dashboard interaktif **What Makes a TikTok Creator Blow Up? (10k Creators)** ini "
        "dirancang dan disusun untuk memenuhi tugas mata kuliah Big Data & Analitik oleh:"
    )

    anggota = [
        {
            "no": "1",
            "nama": "Jovita Divanya Srituka",
            "peran": "Perancangan Arsitektur Dashboard & Halaman Utama (Home)"
        },
        {
            "no": "2",
            "nama": "Defira Rachim",
            "peran": "Eksplorasi Dataset, Filtering Interaktif & Statistik Deskriptif"
        },
        {
            "no": "3",
            "nama": "Novi Kaila",
            "peran": "Visualisasi Pola Algoritma, Analisis Korelasi & Penyusunan Insight"
        }
    ]

    for mhs in anggota:
        with st.container(border=True):
            st.markdown(f"**{mhs['no']}. {mhs['nama']}**")
            st.caption(f"Fokus Kontribusi: {mhs['peran']}")

    st.info(
        "**Tentang Proyek:** Aplikasi web ini dibangun menggunakan bahasa pemrograman **Python** "
        "dengan framework **Streamlit**, **Pandas**, dan **Plotly** untuk membedah pola "
        "viralitas 10.000 kreator TikTok secara interaktif."
    )

st.markdown("---")
st.caption("Kelompok E — Analisis Big Data 10.000 Kreator TikTok | Dibuat dengan Python & Streamlit")

