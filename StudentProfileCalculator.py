import streamlit as st

# =========================
# Judul Aplikasi
# =========================
st.title("🎓 Kalkulator Profil Mahasiswa")
st.markdown("---")

# =========================
# Bagian 1: Profil Mahasiswa
# =========================
st.header("👩‍🎓 Profil Mahasiswa")

# Form input untuk profil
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
    "Program Studi Psikologi",
    "Program Studi Pend. Biologi",
    "Program Studi Pend. Matematika",
    "Program Studi Pend. Matematika",
    "Program Studi Pend. Bahasa dan Sastra Indonesia",
    "Program Studi Pend. Sejarah",
    "Program Studi Pend. Kewarganegaraan",
    "Program Studi Pend. Anak Usia Dini",
    "Program Studi Pend. Guru Sekolah Dasar",
    "Program Studi  Profesi Guru",
    "Program Studi Bahasa Arab",
    "Program Studi Ilmu Keolahragaan",
    "Program Studi Pendidikan Matematika",
    "Program Studi Agroteknologi",
    "Program Studi Agribisnis",
    "Program Studi Akuakultur",
    "Program Studi Pend. Agama Islam",
    "Program Studi Hukum Ekonomi Syariah",
    "Program Studi Pendidikan Agama Islam",
    "Program Studi Farmasi",
    "Program Studi Apoteker",
    "Program Studi lmu Farmasi",
    "Program Studi Sastra Inggris",
    "Program Studi Desain Komunikasi Visual (DKV)",
    "Program Studi Keperawatan ",
    "Program Studi Kedokteran ",
    "Lainnya"
])
minat = st.text_area("Minat Akademik:", placeholder="Contoh: Sistem Informasi Geografis, Pemrograman Mobile Lanjut, dll.")

# Validasi panjang nama dan NIM
if nama and len(nama) > 200:
    st.warning("⚠️ Nama maksimal 200 karakter.")
if nim and len(nim) != 10:
    st.warning("⚠️ NIM harus terdiri dari tepat 10 karakter.")

# Validasi Program Studi belum dipilih
if ProgramStudi == "– Pilih Program Studi –":
    st.info("Silakan pilih Program Studi terlebih dahulu.")

# Tampilkan hasil profil hanya jika semua data lengkap dan valid
if nama and nim and minat and len(nama) <= 200 and len(nim) == 10 and ProgramStudi != "– Pilih Program Studi –":
    st.subheader("📋 Data Profil")
    st.write(f"**Nama:** {nama}")
    st.write(f"**NIM:** {nim}")
    st.write(f"**Program Studi:** {ProgramStudi}")
    st.write(f"**Minat Akademik:** {minat}")
elif nim and len(nim) != 10:
    st.error("NIM harus tepat 10 karakter untuk menampilkan profil.")
elif nama and len(nama) > 200:
    st.error("Nama terlalu panjang, maksimal 200 karakter untuk menampilkan profil.")
else:
    st.info("Lengkapi data profil terlebih dahulu untuk menampilkan hasil.")

st.markdown("---")

# =========================
# Bagian 2: Kalkulator IPK
# =========================
st.header("🧮 Kalkulator IPK")

# Input IPK
sks = st.number_input("Masukkan Jumlah SKS:", min_value=0, step=1)
total_nilai = st.number_input("Masukkan Total Nilai (dalam skala 4):", min_value=0.0, step=0.01)

# Tombol hitung IPK
if st.button("Hitung IPK"):
    if sks > 0:
        ipk = total_nilai / sks
        st.success(f"🎯 IPK Anda adalah: **{ipk:.2f}**")
    else:
        st.error("Jumlah SKS tidak boleh nol.")
