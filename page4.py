#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-21 09:22
# Distributed under terms of the MIT license.

"""
Page 4: Profile
"""

import glob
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


# ==========================================
# FUNGSI BANTUAN MEMUAT FOTO KELOMPOK
# ==========================================
def muat_foto_kelompok(nama_file):
    # GANTI / TAMBAHKAN NAMA FILE FOTO KELOMPOK KAMU DI SINI
    kandidat_file = [
        nama_file,
        "foto_kelompok.jpg",
        "foto_kelompok.jpeg",
        "foto_kelompok.png",
        "photo_profile_big_data.jpg",
        "photo_profile_big_data.jpeg",
        "photo_profile_big_data.png",
        "photo_profile_big_data.HEIC",
    ]

    for pola in ["photo_profile_big*", "photo profile big*", "*kelompok*", "*foto*"]:
        for cocok in sorted(glob.glob(pola)):
            if os.path.isfile(cocok) and cocok not in kandidat_file:
                kandidat_file.append(cocok)

    file_terpilih = next((f for f in kandidat_file if os.path.exists(f)), None)
    if file_terpilih is None:
        return None

    if file_terpilih.lower().endswith(".heic"):
        file_jpg = "photo_profile_big_data_converted.jpg"
        if not os.path.exists(file_jpg):
            try:
                subprocess.run(
                    ["sips", "-s", "format", "jpeg", file_terpilih, "--out", file_jpg],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            except Exception:
                pass
        if os.path.exists(file_jpg):
            return Image.open(file_jpg)

    try:
        return Image.open(file_terpilih)
    except Exception:
        return None


# ==========================================
# KALIMAT PEMBUKA / CERITA KELOMPOK
# ==========================================
# GANTI KALIMAT DI BAWAH INI DENGAN NARASI MENARIK TENTANG KELOMPOK KAMU
st.markdown(
    "### ✨ Cerita di Balik Proyek Kelompok E\n"
    "Menganalisis **10.000 kreator TikTok** bukan sekadar membaca deretan angka dan grafik, "
    "tapi soal menemukan pola seru di balik viralitas, konsistensi konten, dan interaksi audiens. "
    "Kami di **Kelompok E** meracik dashboard ini agar eksplorasi data terasa lebih hidup, "
    "ringkas, dan gampang dipahami siapa saja yang membukanya."
)

st.markdown("")


# ==========================================
# TATA LETAK FOTO & ANGGOTA KELOMPOK
# ==========================================
col_foto, col_profil = st.columns([1.1, 1.3], gap="large")

with col_foto:
    st.subheader("📸 Foto Tim Penyusun")

    # GANTI NAMA FILE DI DALAM TANDA KUTIP JIKA FILE FOTO KAMU PUNYA NAMA SENDIRI
    foto = muat_foto_kelompok("foto_kelompok.jpg")

    if foto is not None:
        st.image(
            foto,
            caption="Tim Penyusun — Kelompok E",
            use_container_width=True
        )
    else:
        st.warning(
            "File foto kelompok belum ditemukan di folder proyek JupyterLab. "
            "Letakkan file foto (disarankan .jpg atau .png) di folder yang sama dengan page4.py."
        )

    # KALIMAT MENARIK / MOTTO SINGKAT DI BAWAH FOTO
    with st.container(border=True):
        st.markdown("**💬 Catatan Singkat Tim**")
        st.write(
            "Dari diskusi santai sampai kejar-kejaran rapiin tampilan dan data, "
            "setiap bagian dashboard ini disusun biar saling melengkapi. "
            "Beda gaya kerja, satu tujuan: bikin insight data jadi enak dibaca."
        )

with col_profil:
    st.subheader("🚀 Anggota Kelompok")
    st.write(
        "Dashboard interaktif **What Makes a TikTok Creator Blow Up? (10k Creators)** ini "
        "dirancang dan disusun untuk memenuhi tugas mata kuliah Big Data & Analitik oleh:"
    )

    # KAMU BISA EDIT NAMA DAN KALIMAT PERAN/DESKRIPSI TIAP ANGGOTA DI SINI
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
            "nama": "Novi Kaila Febriana",
            "peran": "Visualisasi Pola Algoritma, Analisis Korelasi & Penyusunan Insight"
        },
        {
            "no": "4",
            "nama": "Putra Habibie Rudiny",
            "peran": "Profil Kelompok E"
        }
    ]

    for mhs in anggota:
        with st.container(border=True):
            st.markdown(f"**{mhs['no']}. {mhs['nama']}**")
            st.caption(f"Fokus Kontribusi: {mhs['peran']}")

    # KALIMAT PENUTUP / RINGKASAN PROYEK
    st.info(
        "**Tentang Proyek:** Aplikasi web ini dibangun menggunakan **Python**, **Streamlit**, "
        "**Pandas**, dan **Plotly** untuk membedah pola performa **10.000 kreator TikTok** "
        "secara interaktif."
    )

st.markdown("---")
st.caption("Kelompok E — Analisis Big Data 10.000 Kreator TikTok | Dibuat dengan Python & Streamlit")

