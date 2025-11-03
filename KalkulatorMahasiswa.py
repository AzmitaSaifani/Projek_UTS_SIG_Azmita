import streamlit as st

# =======================
# 🎓 KALKULATOR PROFIL MAHASISWA (PUTIH & HITAM CLEAN)
# =======================

st.set_page_config(page_title="Kalkulator Profil Mahasiswa", page_icon="🎓", layout="centered")

# ======== CSS PUTIH & HITAM ========
st.markdown("""
    <style>
    body, .main, .stApp {
        background-color: white !important;
        color: black !important;
    }

    .main {
        padding: 20px;
        border-radius: 10px;
    }

    h1, h2, h3, h4, h5, h6, p, label, span, div {
        color: #000 !important;
    }

    /* Input Box Styling Putih Bersih */
    input, textarea, select {
        background-color: white !important;
        color: black !important;
        border: 1px solid #ccc !important;
        border-radius: 6px !important;
        padding: 8px !important;
    }

    .stTextInput > div > div > input,
    .stTextArea > div > textarea,
    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"] > div {
        background-color: white !important;
        color: black !important;
        border: 1px solid #ccc !important;
        border-radius: 6px !important;
    }

    /* Popover dropdown */
    div[data-baseweb="popover"] {
        background-color: white !important;
        color: black !important;
        border: 1px solid #ccc !important;
    }

    /* Daftar opsi */
    ul[role="listbox"],
    div[role="listbox"] {
        background-color: white !important;
        color: black !important;
        border-radius: 6px !important;
    }

    /* Item dalam dropdown */
    li[role="option"],
    div[role="option"] {
        background-color: white !important;
        color: black !important;
    }

    /* Saat hover atau terpilih */
    li[role="option"]:hover,
    div[role="option"]:hover,
    li[aria-selected="true"],
    div[aria-selected="true"] {
        background-color: #f0f0f0 !important;
        color: black !important;
    }

    /* Panah dropdown */
    .stSelectbox svg {
        fill: black !important;
    }

    /* Tombol */
    .stButton > button {
        background-color: #4CAF50 !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 10px 20px !important;
        font-weight: bold !important;
    }

    .stButton > button:hover {
        background-color: #45a049 !important;
    }

    .stMarkdown, .stAlert {
        color: black !important;
    }
    </style>
""", unsafe_allow_html=True)


# ======== JUDUL UTAMA ========
st.title("🎓 Kalkulator Profil Mahasiswa")
st.markdown("---")

# =======================
# BAGIAN 1: PROFIL MAHASISWA
# =======================
st.header("📝 Profil Mahasiswa")

nama = st.text_input("Nama Mahasiswa:", max_chars=200)
nim = st.text_input("Nomor Induk Mahasiswa (NIM):", max_chars=10)
ProgramStudi = st.selectbox("Program Studi:", [
    "– Pilih Program Studi –",
    "Program Studi Teknik Informatika",
    "Program Studi Teknik Kimia",
    "Program Studi Teknik Sipil",
    "Program Studi Teknik Mesin",
    "Program Studi Teknik Elektro",
    "Program Studi Manajemen",
    "Program Studi Akuntansi",
    "Program Studi Psikologi",
    "Program Studi Pend. Geografi",
    "Program Studi Pend. Biologi",
    "Program Studi Pend. Matematika",
    "Program Studi Pend. Bahasa dan Sastra Indonesia",
    "Program Studi Pend. Sejarah",
    "Program Studi Pend. Kewarganegaraan",
    "Program Studi Pend. Anak Usia Dini",
    "Program Studi Pend. Guru Sekolah Dasar",
    "Program Studi Profesi Guru",
    "Program Studi Bahasa Arab",
    "Program Studi Ilmu Keolahragaan",
    "Program Studi Pendidikan Matematika",
    "Program Studi Agroteknologi",
    "Program Studi Agribisnis",
    "Program Studi Akuakultur",
    "Program Studi Pend. Agama Islam",
    "Program Studi Hukum Ekonomi Syariah",
    "Program Studi Farmasi",
    "Program Studi Apoteker",
    "Program Studi Ilmu Farmasi",
    "Program Studi Sastra Inggris",
    "Program Studi Desain Komunikasi Visual (DKV)",
    "Program Studi Keperawatan",
    "Program Studi Kedokteran",
    "Lainnya"
])
minat = st.text_area("Minat Akademik:", placeholder="Contoh: Pemrograman Berbasis Framework, Keamanan Sistem, dll.")

# =======================
# BAGIAN 2: NILAI & IPK
# =======================
st.header("🧮 Kalkulator IPK")
st.caption("Masukkan data seperti di tabel nilai kampusmu (contoh: Total SKS = 108, Total Nilai = 383.77)")

sks = st.number_input("Masukkan total SKS:", min_value=0, step=1)
total_nilai = st.number_input("Masukkan total nilai (hasil perkalian bobot x SKS):", min_value=0.0, step=0.01)

# =======================
# VALIDASI & HASIL AKHIR
# =======================
if st.button("✅ Tampilkan Hasil Akhir"):
    if (
        nama.strip() == "" or
        nim.strip() == "" or
        len(nim) != 10 or
        ProgramStudi == "– Pilih Program Studi –" or
        minat.strip() == "" or
        sks <= 0 or
        total_nilai <= 0
    ):
        st.warning("Lengkapi semua data terlebih dahulu sebelum menampilkan hasil akhir 🚫")
    else:
        ipk = total_nilai / sks
        st.success("Data lengkap! Berikut hasil profil dan nilai kamu:")
        st.markdown(f"""
        **Nama:** {nama}  
        **NIM:** {nim}  
        **Program Studi:** {ProgramStudi}  
        **Minat Akademik:** {minat}  
        **Total SKS:** {sks}  
        **Total Nilai:** {total_nilai}  
        **IPK:** <span class='ipk'>{ipk:.2f}</span>
        """, unsafe_allow_html=True)

        if ipk >= 3.5:
            st.balloons()
            st.success("Mantap bro! Cumlaude vibes detected 🏆")
        elif ipk >= 3.0:
            st.info("Bagus! Sedikit lagi menuju cumlaude 💪")
        elif ipk >= 2.5:
            st.warning("Masih aman, tapi jangan kendor bro 🔧")
        else:
            st.error("Waduh bro, waktunya semangat lagi 📚🔥")

st.markdown("---")
