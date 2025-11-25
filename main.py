import streamlit as st
import pandas as pd
import plotly.express as px

# --- 1. Konfigurasi Halaman ---
st.set_page_config(page_title="Dashboard Transportasi & Detail", layout="wide")

st.title("🚆 Dashboard & Ensiklopedia Transportasi")
st.markdown("---")

# --- 2. Data Dummy Lengkap ---
data = {
    'Nama_Lokasi': [
        'Bandara Soekarno-Hatta', 
        'Stasiun Manggarai', # <--- Saya ubah dari Gambir ke Manggarai
        'Pelabuhan Merak', 
        'Bandara Ngurah Rai', 'Stasiun Gubeng', 'Pelabuhan Ketapang',
        'Bandara Kualanamu', 'Stasiun Tugu', 'Pelabuhan Bakauheni', 'Terminal Tirtonadi'
    ],
    'Kota': [
        'Tangerang', 
        'Jakarta', # Manggarai ada di Jakarta
        'Cilegon', 
        'Denpasar', 'Surabaya', 'Banyuwangi',
        'Medan', 'Yogyakarta', 'Lampung', 'Solo'
    ],
    'Jenis': [
        'Udara', 
        'Kereta Api', 
        'Laut', 
        'Udara', 'Kereta Api', 'Laut',
        'Udara', 'Kereta Api', 'Laut', 'Bus'
    ],
    'Penumpang_Harian': [120000, 85000, 35000, 60000, 30000, 25000, 40000, 28000, 32000, 15000],
    'Latitude': [-6.1256, -6.2099, -5.9336, -8.7467, -7.2654, -8.1466, 3.6422, -7.7892, -5.8715, -7.5505],
    'Longitude': [106.6558, 106.8502, 105.9928, 115.1668, 112.7519, 114.3961, 98.8776, 110.3635, 105.7533, 110.8174],
    'Deskripsi': [
        "Bandara utama yang melayani wilayah Jabodetabek dan merupakan pintu gerbang utama penerbangan internasional Indonesia.",
        "Stasiun sentral terbesar di Jakarta yang menjadi pusat transit KRL Commuter Line dan Kereta Bandara.", # <--- Deskripsi baru
        "Pelabuhan penyeberangan utama yang menghubungkan pulau Jawa dengan pulau Sumatera via Selat Sunda.",
        "Bandara internasional di Bali, pintu gerbang utama bagi wisatawan mancanegara yang berkunjung ke Indonesia.",
        "Stasiun kereta api terbesar di Surabaya dan Jawa Timur, pusat penghubung jalur lintas selatan dan timur Jawa.",
        "Pelabuhan di Banyuwangi yang menghubungkan Jawa dengan Bali (Gilimanuk). Sangat sibuk saat musim liburan.",
        "Bandara internasional yang melayani kota Medan, dikenal dengan akses kereta bandara (Railink) yang modern.",
        "Stasiun ikonik di jantung kota Yogyakarta, sering menjadi titik awal wisatawan mengeksplorasi Malioboro.",
        "Pelabuhan di Lampung yang menjadi pintu gerbang masuk ke pulau Sumatera dari arah Jawa.",
        "Terminal bus tipe A di Surakarta (Solo) yang terintegrasi dengan Stasiun Solo Balapan melalui Skybridge."
    ],
    'Gambar_URL': [
        "stasiun_manggarai.jpg",
        
        # --- PERUBAHAN DI SINI ---
        "stasiun_manggarai.jpg",  # <--- Menggunakan file lokal Anda
        # -------------------------
        
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Port_of_Merak_2018.jpg/800px-Port_of_Merak_2018.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d3/Ngurah_Rai_International_Airport.jpg/800px-Ngurah_Rai_International_Airport.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Surabaya_Gubeng_Station_2020.jpg/800px-Surabaya_Gubeng_Station_2020.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Ketapang_Port_Banyuwangi.jpg/800px-Ketapang_Port_Banyuwangi.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/Kualanamu_International_Airport.jpg/800px-Kualanamu_International_Airport.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/Yogyakarta_Station_Entrance.jpg/800px-Yogyakarta_Station_Entrance.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/Bakauheni_Port_Lampung.jpg/800px-Bakauheni_Port_Lampung.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/Terminal_Tirtonadi_Solo.jpg/800px-Terminal_Tirtonadi_Solo.jpg"
    ]
}

df = pd.DataFrame(data)

# --- 3. Sidebar Menu ---
st.sidebar.header("🔍 Navigasi")

# Menu 1: Pilih Chart
jenis_chart = st.sidebar.selectbox(
    "1. Pilih Jenis Grafik:",
    ("Bar Chart", "Pie Chart", "Line Chart", "Area Chart", "Map (Peta)")
)

st.sidebar.markdown("---")

# Menu 2: Pilih Detail Lokasi
lokasi_pilihan = st.sidebar.selectbox(
    "2. Lihat Detail Lokasi:",
    df['Nama_Lokasi'].unique()
)

# --- 4. Bagian Atas: Visualisasi Data ---
st.subheader(f"📊 Analisis Data: {jenis_chart}")

if jenis_chart == "Bar Chart":
    fig = px.bar(df, x='Nama_Lokasi', y='Penumpang_Harian', color='Jenis', 
                 title="Jumlah Penumpang Harian", text_auto='.2s')
    st.plotly_chart(fig, use_container_width=True)

elif jenis_chart == "Pie Chart":
    df_group = df.groupby('Jenis')['Penumpang_Harian'].sum().reset_index()
    fig = px.pie(df_group, values='Penumpang_Harian', names='Jenis', 
                 title="Proporsi Moda Transportasi", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

elif jenis_chart == "Line Chart":
    fig = px.line(df, x='Nama_Lokasi', y='Penumpang_Harian', markers=True,
                  title="Grafik Tren Penumpang")
    st.plotly_chart(fig, use_container_width=True)

elif jenis_chart == "Area Chart":
    fig = px.area(df, x='Nama_Lokasi', y='Penumpang_Harian', color='Jenis',
                  title="Volume Penumpang")
    st.plotly_chart(fig, use_container_width=True)

elif jenis_chart == "Map (Peta)":
    fig = px.scatter_mapbox(
        df, lat="Latitude", lon="Longitude", hover_name="Nama_Lokasi", 
        hover_data=["Kota", "Jenis"], color="Jenis", size="Penumpang_Harian",
        size_max=25, zoom=4, mapbox_style="open-street-map"
    )
    fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig, use_container_width=True)

# --- 5. Bagian Bawah: Detail Informasi, Gambar & Deskripsi ---
st.markdown("---") 
st.header("ℹ️ Informasi Detail Lokasi")

# Filter data berdasarkan pilihan di sidebar
detail = df[df['Nama_Lokasi'] == lokasi_pilihan].iloc[0]

col1, col2 = st.columns([1, 2])

with col1:
    # Menampilkan Gambar
    try:
        # Streamlit akan otomatis mendeteksi apakah ini URL atau File Lokal
        st.image(detail['Gambar_URL'], caption=f"Foto: {detail['Nama_Lokasi']}", use_container_width=True)
    except Exception as e:
        st.error(f"Gagal memuat gambar: {detail['Gambar_URL']}")
        st.caption("Pastikan file ada di folder yang sama dengan main.py")

with col2:
    st.subheader(detail['Nama_Lokasi'])
    st.caption(f"📍 {detail['Kota']} | ✈️/🚆/🚢 Jenis: {detail['Jenis']}")
    
    st.write("### Deskripsi:")
    st.write(detail['Deskripsi'])
    
    st.write("### Statistik Harian:")
    st.metric(label="Rata-rata Penumpang Harian", value=f"{detail['Penumpang_Harian']:,} Orang")

# --- 6. Data Tabel (Expander) ---
with st.expander("Lihat Semua Data Mentah"):
    st.dataframe(df)