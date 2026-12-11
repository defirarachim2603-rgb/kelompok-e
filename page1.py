#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

"""
Halaman Utama (Home) - Analisis Faktor Viralitas 10.000 Kreator TikTok
"""

import streamlit as st

st.set_page_config(
    page_title="Analisis 10k Kreator TikTok",
    layout="wide",
)

# Bagian Header & Identitas
st.title("Selamat Datang di Dashboard Analisis TikTok")
st.caption("Eksplorasi Big Data — Menguak Faktor di Balik Meledaknya Kreator TikTok")
st.write("Ini tugas Joy — Analisis berbasis data untuk menemukan pola kesuksesan para kreator.")


# Banner Menarik - Ganti dengan WELCOME_TIKTOK.png Anda
st.image("WELCOME_TIKTOK.jpeg", use_container_width=True, caption="Visualisasi Studi Kasus: Apa yang Membuat Kreator TikTok Viral? (10.000 Akun)")


st.markdown("---")

# Ringkasan Angka Utama yang Menggugah Rasa Ingin Tahu
st.subheader("Sekilas Tentang Data yang Kita Analisis")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(
        label="Populasi Kreator Diambil",
        value="10.000 Akun",
        delta="Skala Global & Multinasional"
    )
with col2:
    st.metric(
        label="Persentase Akun Viral (Blew Up)",
        value="10,01%",
        delta="Hanya 1.001 kreator yang berhasil"
    )
with col3:
    st.metric(
        label="Varian Niche Konten",
        value="14 Kategori",
        delta="Comedy, Finance, Gaming, dll."
    )
with col4:
    st.metric(
        label="Rata-rata Penonton Tertahan (3s)",
        value="57,77%",
        delta="Kunci utama meloloskan FYP"
    )

st.markdown("---")

# Menggunakan 2 Kolom Seimbang untuk Cerita (Storytelling) Data
col_cerita, col_arsitektur = st.columns([1.2, 1.1])

with col_cerita:
    st.subheader("Kenapa Sebagian Kecil Kreator Bisa Meledak, Sedangkan yang Lain Tetap Redup?")
    st.markdown("""
    Banyak orang mengira menjadi viral di TikTok hanyalah masalah **keberuntungan** atau semata-mata karena jumlah **pengikut (followers)** yang besar. Namun, apakah data berkata demikian?
    
    Analisis data pada halaman-halaman berikutnya akan membongkar dinamika dan korelasi dari 10.000 aktivitas kreator. Melalui pendekatan berbasis data, kita mencoba menguak **formula viralitas** dengan mengukur bagaimana interaksi penonton bekerja saat detik-detik krusial pertama video diputar.
    
    #### Mengapa Studi Ini Penting?
    * **Menguji Mitos**: Membuktikan apakah jumlah followers menentukan seberapa sering video Anda viral (`viral_videos_90d`).
    * **Strategi Durasi**: Menemukan waktu optimal video Anda (`avg_video_sec`) agar audiens betah menonton.
    * **Kekuatan "3-Detik Pertama"**: Mengukur seberapa vital pengaruh retensi 3 detik awal (`hook_3s_retention_pct`) terhadap kemungkinan meledaknya akun (`blew_up`).
    """)

with col_arsitektur:
    st.subheader("Data Apa yang Sedang Kita Amati?")
    st.markdown("""
    Aplikasi ini dibangun menggunakan basis data komprehensif **`tiktok_creators.csv`** yang memuat 21 variabel penting. Variabel ini kami kelompokkan ke dalam 3 kluster besar agar Anda dapat menganalisisnya secara bertahap:
    
    1. **Identitas & Kategori Kreator**
       * Menjawab hubungan asal negara (`country`) dan segmentasi minat (`niche`) dengan performa akun.
       
    2. **Pola Pembuatan Konten**
       * Mengamati konsistensi melalui frekuensi post mingguan (`posts_per_week`), durasi, penggunaan musik yang sedang tren (`trending_audio_pct`), hingga seberapa sering mereka melakukan kolaborasi (`collabs_last_90d`).
       
    3. **Indikator Interaksi (Engagement)**
       * Mendalami pola retensi hook 3 detik, laju komentar per 1k views (`comments_per_1k_views`), dan shares per 1k views (`shares_per_1k_views`).
    """)

st.markdown("---")

# CTA (Call to Action) & Navigasi dengan Kotak Info Visual Modern
st.subheader("Langkah Eksplorasi Anda")
st.info("""
**Sudah Siap Membedah Datanya?**
Pindah ke halaman **Page 2 (Eksplorasi Data)** melalui panel menu di sebelah kiri untuk melihat langsung baris-baris data kreator, menyaring sesuai kategori, dan menggali pola interaksi mereka!
""")

st.caption("Sumber Data: tiktok_creators.csv | Dibuat dengan Streamlit, pandas, dan Visual Analytics")