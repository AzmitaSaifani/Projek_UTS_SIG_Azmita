import streamlit as st

# =======================
# 🎓 KALKULATOR PROFIL MAHASISWA
# =======================

st.set_page_config(page_title="Kalkulator Profil Mahasiswa", page_icon="🎓", layout="centered")

# ======== GAYA TAMPILAN ========
st.markdown("""
    <style>
    body {
        background-color: #111;
        color: #f5f5f5;
    }
    .title {
        color: #0dcaf0;
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        letter-spacing: 1px;
    }
    .section {
        border: 1px solid #333;
        border-radius: 12px;
        padding: 20px;
        background-color: #1e1e1e;
        margin-top: 15px;
    }
    .ipk {
        color: #00ff99;
        font-size: 1.4em;
        font-weight: bold;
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