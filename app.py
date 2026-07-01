import streamlit as st
import pandas as pd
import joblib

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Deteksi Kualitas Air",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CSS
# ==========================================

st.markdown("""
<style>

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

header{
    visibility:hidden;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

html,body,[class*="css"]{
    font-family:Arial,sans-serif;
}

.hero{
    background:linear-gradient(135deg,#2563EB,#38BDF8);
    padding:35px;
    border-radius:18px;
    color:white;
    margin-bottom:25px;
}

.hero h1{
    color:white;
    margin-bottom:5px;
}

.card{
    background:#ffffff;
    border-radius:16px;
    padding:20px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.08);
}

.footer{
    text-align:center;
    color:gray;
    margin-top:60px;
    font-size:14px;
}

</style>
""",unsafe_allow_html=True)

# ==========================================
# LOAD MODEL
# ==========================================

loaded = joblib.load("model/model.pkl")

if isinstance(loaded,dict):
    model = loaded["model"]
else:
    model = loaded

# ==========================================
# SESSION
# ==========================================

if "history" not in st.session_state:
    st.session_state.history=[]

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("💧 Menu")

menu = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "📊 Prediksi",
        "ℹ Tentang"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("Random Forest")

st.sidebar.info("""
Dataset

Provinsi Aceh
""")
# ======================================================
# HOME
# ======================================================

if menu == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>💧 Sistem Deteksi Kualitas Air</h1>
        <p>
        Prediksi kualitas air menggunakan algoritma
        <b>Random Forest</b> berdasarkan parameter
        kualitas air dari <b>Provinsi Aceh</b>.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            label="📄 Dataset",
            value="562 Data"
        )

    with c2:
        st.metric(
            label="🧪 Parameter",
            value="9"
        )

    with c3:
        st.metric(
            label="🤖 Model",
            value="Random Forest"
        )

    with c4:
        st.metric(
            label="🎯 Kategori",
            value="5"
        )

    st.divider()

    kiri, kanan = st.columns([1.2,1])

    with kiri:

        st.subheader("Tentang Sistem")

        st.write("""
Website ini digunakan untuk membantu memprediksi kondisi kualitas air
berdasarkan sembilan parameter kualitas air menggunakan algoritma
**Random Forest**.

Dataset berasal dari hasil pengelompokan data kualitas air Provinsi Aceh
menggunakan algoritma **K-Means Clustering**.
""")

        st.info("""
Sistem akan mengelompokkan kualitas air menjadi:

• Sangat Baik

• Baik

• Sedang

• Buruk

• Sangat Buruk
""")

    with kanan:

        st.subheader("Parameter Yang Digunakan")

        st.success("""
✅ pH

✅ DO (mg/L)

✅ BOD (mg/L)

✅ COD (mg/L)

✅ NO3-N (mg/L)

✅ Nitrit

✅ Kadmium

✅ Hydrargyrum

✅ Plumbum
""")

    st.divider()

    st.subheader("Alur Prediksi")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("""
### 1️⃣ Input

Masukkan nilai
9 parameter
kualitas air.
""")

    with col2:
        st.info("""
### 2️⃣ Proses

Model Random
Forest akan
melakukan
prediksi.
""")

    with col3:
        st.info("""
### 3️⃣ Output

Menampilkan
kategori kualitas
air beserta
statusnya.
""")

    st.divider()

    st.caption(
        "Website Deteksi Kualitas Air • Random Forest • Kelompok 5"
    )
# ======================================================
# PREDIKSI
# ======================================================

elif menu == "📊 Prediksi":

    st.markdown("""
    <div class="hero">
        <h1>📊 Prediksi Kualitas Air</h1>
        <p>
        Masukkan nilai parameter kualitas air,
        kemudian klik tombol <b>Prediksi</b>.
        </p>
    </div>
    """, unsafe_allow_html=True)

    kiri, kanan = st.columns([1.2,1])

    with kiri:

        st.subheader("Input Parameter")

        ph = st.number_input(
            "pH",
            min_value=0.0,
            max_value=14.0,
            value=7.0,
            step=0.1
        )

        do = st.number_input(
            "DO (mg/L)",
            value=5.0,
            step=0.1
        )

        bod = st.number_input(
            "BOD (mg/L)",
            value=2.0,
            step=0.1
        )

        cod = st.number_input(
            "COD (mg/L)",
            value=10.0,
            step=0.1
        )

        no3 = st.number_input(
            "NO3-N (mg/L)",
            value=0.5,
            step=0.1
        )

        nitrit = st.number_input(
            "Nitrit (mg/L)",
            value=0.01,
            step=0.01,
            format="%.3f"
        )

        kadmium = st.number_input(
            "Kadmium (mg/L)",
            value=0.001,
            step=0.001,
            format="%.3f"
        )

        hydrargyrum = st.number_input(
            "Hydrargyrum (mg/L)",
            value=0.001,
            step=0.001,
            format="%.3f"
        )

        plumbum = st.number_input(
            "Plumbum (mg/L)",
            value=0.001,
            step=0.001,
            format="%.3f"
        )

        prediksi = st.button(
            "🔍 Prediksi",
            use_container_width=True
        )

    with kanan:

        st.subheader("Hasil Prediksi")

        hasil_box = st.empty()

        status_box = st.empty()

        confidence_box = st.empty()

        rekomendasi_box = st.empty()
    # ======================================================
    # PROSES PREDIKSI
    # ======================================================

    if prediksi:

        data_input = pd.DataFrame({
            "pH": [ph],
            "DO (mg/L)": [do],
            "BOD (mg/L)": [bod],
            "COD (mg/L)": [cod],
            "NO3-N (mg/L)": [no3],
            "nitrit_mg/L": [nitrit],
            "Kadmium_mg/L": [kadmium],
            "Hydrargyrum_mg/L": [hydrargyrum],
            "Plumbum_mg/L": [plumbum]
        })

        hasil = model.predict(data_input)[0]

        try:
            confidence = model.predict_proba(data_input).max() * 100
        except:
            confidence = None

        # ==========================================
        # STATUS DAN REKOMENDASI
        # ==========================================

        if hasil == "Sangat Baik":

            status = "✅ Aman"

            rekomendasi = """
✔ Air layak digunakan.

✔ Pertahankan kualitas air.

✔ Lakukan monitoring berkala.
"""

            hasil_box.success("🟢 SANGAT BAIK")

        elif hasil == "Baik":

            status = "✅ Aman"

            rekomendasi = """
✔ Air masih layak digunakan.

✔ Tetap lakukan pemantauan.

✔ Hindari sumber pencemar baru.
"""

            hasil_box.success("🟢 BAIK")

        elif hasil == "Sedang":

            status = "⚠️ Perlu Pengolahan"

            rekomendasi = """
✔ Sebaiknya dilakukan pengolahan.

✔ Pantau kualitas air.

✔ Kurangi pencemaran.
"""

            hasil_box.warning("🟡 SEDANG")

        elif hasil == "Buruk":

            status = "❌ Tidak Aman"

            rekomendasi = """
✖ Tidak disarankan digunakan.

✖ Lakukan pengolahan.

✖ Identifikasi sumber pencemar.
"""

            hasil_box.warning("🟠 BURUK")

        else:

            status = "❌ Tidak Aman"

            rekomendasi = """
✖ Air tidak layak digunakan.

✖ Lakukan pengolahan segera.

✖ Cari sumber pencemaran.
"""

            hasil_box.error("🔴 SANGAT BURUK")

        status_box.info(f"**Status :** {status}")

        if confidence is not None:

            confidence_box.progress(
                min(int(confidence),100)
            )

            confidence_box.write(
                f"**Confidence : {confidence:.2f}%**"
            )

        rekomendasi_box.success(rekomendasi)

        # ==========================================
        # RINGKASAN PARAMETER
        # ==========================================

        st.divider()

        st.subheader("📋 Ringkasan Parameter")

        ringkasan = pd.DataFrame({

            "Parameter":[
                "pH",
                "DO",
                "BOD",
                "COD",
                "NO3-N",
                "Nitrit",
                "Kadmium",
                "Hydrargyrum",
                "Plumbum"
            ],

            "Nilai":[
                ph,
                do,
                bod,
                cod,
                no3,
                nitrit,
                kadmium,
                hydrargyrum,
                plumbum
            ]

        })

        st.dataframe(
            ringkasan,
            use_container_width=True,
            hide_index=True
        )

        # ==========================================
        # GRAFIK
        # ==========================================

        st.subheader("📊 Grafik Parameter")

        grafik = ringkasan.set_index("Parameter")

        st.bar_chart(
            grafik,
            height=400
        )

        # ==========================================
        # RIWAYAT
        # ==========================================

        st.session_state.history.append({

            "Kategori": hasil,

            "Status": status,

            "Confidence":
            f"{confidence:.2f}%"
            if confidence is not None
            else "-"
        })

    # ==========================================
    # TAMPILKAN RIWAYAT
    # ==========================================

    if len(st.session_state.history)>0:

        st.divider()

        col1,col2=st.columns([5,1])

        with col1:

            st.subheader("🕘 Riwayat Prediksi")

        with col2:

            if st.button("🗑 Hapus"):

                st.session_state.history=[]

                st.rerun()

        st.dataframe(

            pd.DataFrame(
                st.session_state.history
            ),

            hide_index=True,

            use_container_width=True

        )
# ======================================================
# TENTANG
# ======================================================

elif menu == "ℹ Tentang":

    st.markdown("""
    <div class="hero">
        <h1>ℹ Tentang Website</h1>
        <p>
        Informasi mengenai sistem deteksi kualitas air.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Deskripsi")

        st.write("""
Website ini dikembangkan untuk membantu
memprediksi kualitas air berdasarkan
parameter fisika dan kimia air.

Metode klasifikasi yang digunakan
adalah **Random Forest**.
""")

        st.subheader("Dataset")

        st.write("""
Dataset berasal dari data kualitas air
Provinsi Aceh yang telah melalui proses
clustering menggunakan algoritma
**K-Means Clustering**.
""")

    with col2:

        st.subheader("Teknologi")

        st.success("""
✅ Python

✅ Streamlit

✅ Scikit-Learn

✅ Random Forest

✅ K-Means

✅ Pandas
""")

        st.subheader("Kategori")

        st.info("""
🟢 Sangat Baik

🟢 Baik

🟡 Sedang

🟠 Buruk

🔴 Sangat Buruk
""")

    st.divider()

    st.subheader("Informasi Pengembang")

    st.write("""
Kelompok 5

Program Studi Teknik Informatika

Website ini dibuat sebagai implementasi
Machine Learning untuk mendeteksi
kualitas air menggunakan algoritma
Random Forest.
""")

# ======================================================
# FOOTER
# ======================================================

st.markdown("---")

st.markdown(
"""
<div class="footer">

<b>💧 Sistem Deteksi Kualitas Air</b>

<br>

Machine Learning • Random Forest

<br>

Dataset Kualitas Air Provinsi Aceh

<br><br>

© 2026 Kelompok 5

</div>
""",
unsafe_allow_html=True
)