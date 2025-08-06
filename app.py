import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import numpy as np
from streamlit_option_menu import option_menu



# Load dataset
df = pd.read_csv("fix23juni.csv")

# Hitung metrik
total_mahasiswa = df['Jumlah Siswa'].sum()
total_sekolah = df['Asal Sekolah'].nunique()
total_kabkota = df['Kab/Kota Sekolah'].nunique()

# Page config
st.set_page_config(page_title="Dashboard", layout="wide")

# Navbar custom HTML
st.markdown("""
<style>
    /* Navbar dengan gradien merah keputihan */
    .navbar {
        background: linear-gradient(to right, #ff4b4b, #ff9999);
        padding: 15px 30px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: white;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    
    .navbar-title {
        font-size: 30px;
        font-weight: bold;
    }
    
    .navbar-menu {
        display: flex;
        gap: 20px;
    }
    
    .navbar-menu a {
        color: white;
        text-decoration: none;
        font-weight: 500;
        padding: 5px 10px;
        border-radius: 5px;
    }
    
    .navbar-menu a:hover {
        background-color: rgba(255,255,255,0.2);
    }
    
    /* Style untuk square cards */
    
    .card-container {
        display: flex;
        gap: 20px;
        margin-bottom: 30px;
    }
    
    .card {
        flex: 1;
        background: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .card-title {
        font-size: 16px;
        color: #666;
        margin-bottom: 10px;
    }
    
    .card-value {
        font-size: 28px;
        font-weight: bold;
        color: #ff4b4b;
    }
    

</style>
""", unsafe_allow_html=True)

# 3. Membuat Navbar Custom
# Navbar custom
st.markdown("""
<div class="navbar">
    <div class="navbar-menu">
        <h1>Dashboard</h1>
    </div>
    <div class="navbar-title">Telkom University</div>
</div>
""", unsafe_allow_html=True)

# Menu navigasi dengan desain yang diperbaiki
selected = option_menu(
    menu_title=None,
    options=["Analisis Deskriptif", "Analisis Clustering"],
    icons=["bar-chart-line", "boxes"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "15px",
            "margin": "0!important",
             "max-width": "1800px",
            "background-color": "#f9f9f9",
        },
        "icon": {
            "color": "red",
            "font-size": "20px" 
        }, 
        "nav-link": {
            "font-size": "20px",
            "font-weight": "bold",
            "text-align": "center",
            "margin": "0px",
            "padding": "10px 20px!important",  
            "--hover-color": "#eee",
            "height": "100%",
            "display": "flex",
            "align-items": "center",
            "justify-content": "center"
        },
        "nav-link-selected": {
            "background-color": "#2c3e50",
            "font-weight": "normal",
            "padding": "10px 20px!important"  
        },
    }
)

# Konten berdasarkan halaman yang dipilih
if selected == "Analisis Deskriptif":
    st.title("Detail Dataset")
     # ========================================

    # Detail Data

    # ========================================
    total_mahasiswa = df['Jumlah Siswa'].sum() if 'Jumlah Siswa' in df.columns else 0
    total_sekolah = df['Asal Sekolah'].nunique() if 'Asal Sekolah' in df.columns else 0
    total_kabkota = df['Kab/Kota Sekolah'].nunique() if 'Kab/Kota Sekolah' in df.columns else 0
    st.markdown("""
        <div class="card-container">
            <div class="card">
                <div class="card-title">Total Mahasiswa</div>
                <div class="card-value">6,353</div>
            </div>
            <div class="card">
                <div class="card-title">Total Sekolah</div>
                <div class="card-value">{:,}</div>
            </div>
            <div class="card">
                <div class="card-title">Total Kab/Kota</div>
                <div class="card-value">{:,}</div>
            </div>
        </div>
        """.format(total_sekolah, total_kabkota), unsafe_allow_html=True)
     # ========================================

    # Pie chart

    # ========================================
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.title("Distribusi Cluster")

    # Mapping untuk nama cluster (tetap pertahankan angka cluster)
    cluster_labels = {
        0: "0 (High Value Customers)",
        1: "1 (Core Customers)",  
        2: "2 (Lost Customers)"   
    }

    # Menghitung jumlah cluster
    cluster_counts = df['Cluster'].value_counts().reset_index()
    cluster_counts.columns = ['Cluster', 'Count']

    # Membuat kolom baru untuk label yang menggabungkan angka dan keterangan
    cluster_counts['Cluster_Label'] = cluster_counts['Cluster'].map(cluster_labels)

    # Membuat pie chart
    fig = px.pie(
        cluster_counts,
        values='Count',
        names='Cluster_Label',  # Menggunakan label yang sudah dikombinasikan
        color='Cluster',       # Tetap menggunakan angka cluster untuk warna
        color_discrete_map={
            0: '#FF3B30',
            1: '#0074D9', 
            2: '#87CEFA'
        }
    )

    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hole=0.3
    )

    # Menambahkan keterangan di pojok kanan atas
    fig.update_layout(
        legend=dict(
            title="Keterangan Cluster:",
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="right",
            x=1.3
        )
    )

    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    # ========================================
    # Tabel Detail per Cluster (Kolom Tertentu)
    # ========================================
    st.title("📋 Detail Data per Cluster")

    # Dropdown untuk memilih cluster
    cluster_terpilih = st.selectbox("Pilih Cluster untuk Tabel Detail", sorted(df['Cluster'].unique()), key="cluster_tabel")

    # Filter dan pilih kolom yang diperlukan
    kolom_ditampilkan = ['Asal Sekolah', 'Cluster']
    tabel_cluster_df = df[df['Cluster'] == cluster_terpilih][kolom_ditampilkan]

    # Tampilkan tabel
    st.dataframe(tabel_cluster_df.reset_index(drop=True))
     # ========================================

    # Tren total penerimaan mahasiswa

    # ========================================
    # 1. Persiapan Data Temporal
    tahun_columns = ['2020', '2021', '2022', '2023', '2024']
    df_tahun = df[tahun_columns].sum().reset_index()
    df_tahun.columns = ['Tahun', 'Jumlah Mahasiswa']

    # Pastikan kolom Tahun bertipe integer
    df_tahun['Tahun'] = df_tahun['Tahun'].astype(int)

    
    # 2. bar Chart Dasar 
    st.title("Tren Total Penerimaan")

    # Buat diagram batang
    fig_bar = px.bar(
        df_tahun,
        x="Tahun",
        y="Jumlah Mahasiswa",
        text="Jumlah Mahasiswa",
        title="Tren Total Penerimaan Mahasiswa per Tahun",
        labels={"Jumlah Mahasiswa": "Total Mahasiswa"},
        color_discrete_sequence=["#FF4B4B"]
    )

    fig_bar.update_traces(textposition='outside')
    fig_bar.update_layout(
        xaxis=dict(dtick=1),
        hovermode="x unified",
        yaxis_title="Jumlah Mahasiswa",
        xaxis_title="Tahun"
    )

    st.plotly_chart(fig_bar, use_container_width=True)
    # 1. Persiapan Data
    tahun_columns = [str(col) for col in [2020, 2021, 2022, 2023, 2024] if str(col) in df.columns]

     # ========================================

    # Tren Penerimaan Mahasiswa

    # ========================================
    # Judul Aplikasi
    st.title('📈 Tren Penerimaan Mahasiswa')

    # 2. Filter Interaktif di Bawah Judul
    st.subheader("🔍 Filter Data")

    # Membuat columns untuk filter
    col1, col2 = st.columns(2)

    with col1:
        # Pilih Sekolah dengan default 3 sekolah pertama
        selected_schools = st.multiselect(
            "Pilih Asal Sekolah",
            options=df['Asal Sekolah'].unique(),
            default=df['Asal Sekolah'].head(3).tolist(),
            key="school_selector"
        )

    with col2:
        # Pilih Tahun dengan default semua tahun
        selected_years = st.multiselect(
            "Pilih Tahun",
            options=tahun_columns,
            default=tahun_columns,
            key="year_selector"
        )

    # 3. Visualisasi Tren per Sekolah
    st.subheader(f"Tren Penerimaan ({', '.join(selected_years)})")

    # Pastikan selected_years adalah list of string tahun yang valid
    selected_years = [str(y) for y in selected_years if str(y).isdigit()]

    # Filter data
    df_filtered = df[df['Asal Sekolah'].isin(selected_schools)]

    # Melt data untuk line chart
    df_melted = pd.melt(
        df_filtered,
        id_vars=['Asal Sekolah', 'Kab/Kota Sekolah', 'Cluster'],
        value_vars=selected_years,
        var_name='Tahun',
        value_name='Jumlah'
    )

    # Pastikan kolom Tahun dalam bentuk integer agar X-axis rapi
    df_melted['Tahun'] = df_melted['Tahun'].astype(int)

    # Buat visualisasi
    fig = px.line(
        df_melted,
        x="Tahun",
        y="Jumlah",
        color="Asal Sekolah",
        line_dash="Cluster" if 'Cluster' in df.columns else None,
        hover_data=["Kab/Kota Sekolah"],
        markers=True,
        height=500,
        title=f"Tren Penerimaan {len(selected_schools)} Sekolah Terpilih"
    )

    # Customisasi layout
    fig.update_layout(
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        xaxis_title="Tahun",
        yaxis_title="Jumlah Mahasiswa",
        xaxis=dict(tickmode='linear', dtick=1)  # Paksa tampil tahun integer per 1 langkah
    )

    st.plotly_chart(fig, use_container_width=True)

    # Tampilkan data mentah
    with st.expander("🔍 Lihat Data Mentah"):
        st.dataframe(df_melted.sort_values(['Asal Sekolah', 'Tahun']), 
                    hide_index=True,
                    height=300)
    # ========================================

    # Distribusi Jenis Sekolah

    # ========================================  
    # Judul Aplikasi
    st.title('📊 Distribusi Jenis Sekolah')
    # 1. Hitung jumlah sekolah per jenis
    jenis_counts = df[['Asal Sekolah', 'Jenis Sekolah']].drop_duplicates()['Jenis Sekolah'].value_counts().reset_index()
    jenis_counts.columns = ['Jenis Sekolah', 'Jumlah Sekolah']

    # Bar Chart
    fig_bar = px.bar(jenis_counts.sort_values('Jumlah Sekolah', ascending=False),
                    x='Jenis Sekolah',
                    y='Jumlah Sekolah',
                    color='Jenis Sekolah',
                    text='Jumlah Sekolah',
                    title='Jumlah Sekolah per Jenis')
    st.plotly_chart(fig_bar, use_container_width=True)
        
    # Bonus: Filter berdasarkan jenis sekolah jika ingin melihat detail
    selected_jenis = st.selectbox(
        "Pilih Jenis Sekolah untuk Melihat Detail:",
        jenis_counts['Jenis Sekolah'].unique()
    )

    filtered_df = df[df['Jenis Sekolah'] == selected_jenis]
    st.write(f"**Daftar Sekolah untuk Jenis {selected_jenis}:**")
    st.dataframe(filtered_df[['Asal Sekolah', 'Kab/Kota Sekolah']].drop_duplicates(),
            hide_index=True)



elif selected == "Analisis Clustering":
     # ========================================

    # 3D Scatter Plot RFM Clustering - Berdasarkan Asal Sekolah

    # ========================================
    st.title("3D Scatter Plot RFM Clustering - Berdasarkan Asal Sekolah")

    required_columns = ['Asal Sekolah', 'Recency', 'Frequency', 'Monetary', 'Cluster']
    if all(col in df.columns for col in required_columns):
        # Batasi nilai Recency, Frequency, Monetary ke skala 1-5
        df['Recency'] = df['Recency'].clip(1, 5)
        df['Frequency'] = df['Frequency'].clip(1, 5)
        df['Monetary'] = df['Monetary'].clip(1, 5)

        # Mapping untuk label cluster
        cluster_labels = {
            '0': '0 (High Value Customers)',
            '1': "1 (Core Customers)" ,  # Tukar dari Core menjadi Lost
            '2': "2 (Lost Customers)"   # Tukar dari Lost menjadi Core
        }
        
        # Buat kolom baru untuk label cluster
        df['Cluster_Label'] = df['Cluster'].astype(str).map(cluster_labels)

        # Visualisasi 3D scatter
        fig = px.scatter_3d(
            df,
            x='Recency',
            y='Frequency',
            z='Monetary',
            color='Cluster_Label',  # Gunakan label yang sudah dikombinasikan
            hover_name='Asal Sekolah',
            title='3D Scatter Plot of RFM Variables by Cluster',
            color_discrete_map={
                '0 (High Value Customers)': 'red',
                '1 (Core Customers)': 'darkblue',
                '2 (Lost Customers)': 'lightblue',
            }
        )

        # Set sumbu agar hanya tampil bilangan bulat dari 1 sampai 5
        fig.update_layout(
            scene=dict(
                xaxis=dict(title='Recency', tickmode='linear', tick0=1, dtick=1, range=[1, 5]),
                yaxis=dict(title='Frequency', tickmode='linear', tick0=1, dtick=1, range=[1, 5]),
                zaxis=dict(title='Monetary', tickmode='linear', tick0=1, dtick=1, range=[1, 5])
            ),
            width=500,
            height=800,
            legend=dict(
                title="Keterangan Cluster:",
                orientation="v",
                yanchor="top",
                y=0.9,
                xanchor="right",
                x=1.2
            )
        )

        st.plotly_chart(fig)

        # Dropdown pilih sekolah
        selected_school = st.selectbox(
            "Pilih satu Asal Sekolah untuk melihat yang memiliki nilai RFM sama:",
            sorted(df['Asal Sekolah'].unique())
        )

        # Ambil nilai RFM dari sekolah terpilih
        selected_rfm = df[df['Asal Sekolah'] == selected_school][['Recency', 'Frequency', 'Monetary']].iloc[0]

        # Cari sekolah lain dengan RFM yang sama
        same_rfm_schools = df[
            (df['Recency'] == selected_rfm['Recency']) &
            (df['Frequency'] == selected_rfm['Frequency']) &
            (df['Monetary'] == selected_rfm['Monetary'])
        ]

        # Tampilkan hasil
        if len(same_rfm_schools) > 1:
            st.subheader("Sekolah dengan nilai RFM yang sama:")
            st.dataframe(same_rfm_schools[['Asal Sekolah', 'Recency', 'Frequency', 'Monetary', 'Cluster_Label']])
        else:
            st.info("Tidak ada sekolah lain dengan nilai RFM yang sama.")
    else:
        st.error("Pastikan file memiliki kolom: 'Asal Sekolah', 'Recency', 'Frequency', 'Monetary', dan 'Cluster'.")

        # ========================================
    # Top 10 Kab/Kota Asal Sekolah
    # ========================================
    st.title("📊 Top 10 Kab/Kota Sekolah per Cluster")

    # Mapping untuk label cluster yang sudah dikoreksi
    cluster_labels = {
        0: "0 - High Value Customers",
        1: "1 - Core Customers",  
        2: "2 - Lost Customers"   
    }

    # Dropdown untuk memilih cluster dengan label yang sudah dikoreksi
    cluster_options = sorted(df['Cluster'].unique())
    cluster_pilihan = st.selectbox(
        "Pilih Cluster", 
        cluster_options, 
        key="cluster1",
        format_func=lambda x: cluster_labels[x]  # Menampilkan label lengkap di dropdown
    )

    # Pengaturan ukuran dalam expander
    with st.expander("🔧 Pengaturan Ukuran Grafik Kab/Kota"):
        width_kota = st.slider("Lebar Grafik", 400, 1000, 700, key="width1")
        height_kota = st.slider("Tinggi Grafik", 300, 800, 500, key="height1")

    # Filter berdasarkan cluster yang dipilih
    filtered_df = df[df['Cluster'] == cluster_pilihan]

    # Hitung jumlah sekolah per kab/kota
    top_kota = (
        filtered_df.groupby('Kab/Kota Sekolah')
        .size()
        .reset_index(name='Jumlah Sekolah')
        .sort_values(by='Jumlah Sekolah', ascending=False)
        .head(10)
        .sort_values(by='Jumlah Sekolah', ascending=False)
    )

    # Tambahkan kolom cluster dengan label lengkap
    top_kota['Cluster_Label'] = cluster_labels[cluster_pilihan]

    # Warna khusus per cluster (sesuai dengan label baru)
    custom_colors = {
        "0 - High Value Customers": '#FF3B30',   # Merah
        "1 - Core Customers": '#0074D9',        # Biru Muda (sekarang untuk cluster 2)
        "2 - Lost Customers": '#87CEFA'         # Biru Tua (sekarang untuk cluster 1)
    }

    # Plot dengan Plotly
    fig = px.bar(
        top_kota,
        x='Jumlah Sekolah',
        y='Kab/Kota Sekolah',
        color='Cluster_Label',
        orientation='h',
        color_discrete_map=custom_colors,
        title=f"Top 10 Kab/Kota Sekolah - {cluster_labels[cluster_pilihan]}"
    )

    # Nilai terbesar di atas
    fig.update_layout(
        yaxis=dict(autorange="reversed"),
        width=width_kota,
        height=height_kota,
        legend_title_text="Keterangan Cluster"
    )

    st.plotly_chart(fig, use_container_width=False)

    # ========================================
    # Tabel Detail Kab/Kota Sekolah per Cluster
    # ========================================
    st.subheader("📋 Detail Kab/Kota Sekolah per Cluster")

    # Hitung ulang semua Kab/Kota di cluster yang dipilih
    detail_kota = (
        filtered_df.groupby('Kab/Kota Sekolah')
        .size()
        .reset_index(name='Jumlah Sekolah')
        .sort_values(by='Jumlah Sekolah', ascending=False)
    )

    # Tambahkan label cluster sebagai kolom
    detail_kota['Cluster'] = cluster_labels[cluster_pilihan]

    # Tampilkan tabel
    st.dataframe(detail_kota.reset_index(drop=True))
        # ========================================
    # Detail Asal Sekolah per Kab/Kota Sekolah dan Cluster
    # ========================================
    st.subheader("🏫 Detail Asal Sekolah per Kab/Kota dan Cluster")

    # Ambil daftar kab/kota dari cluster terpilih
    kabkota_terpilih = st.selectbox(
        "Pilih Kab/Kota Sekolah", 
        sorted(filtered_df['Kab/Kota Sekolah'].unique()), 
        key="kabkota_detail"
    )

    # Filter asal sekolah berdasarkan cluster & kab/kota
    detail_sekolah = filtered_df[filtered_df['Kab/Kota Sekolah'] == kabkota_terpilih][
        ['Asal Sekolah', 'Kab/Kota Sekolah', 'Cluster', 'Recency', 'Frequency', 'Monetary']
    ].copy()

    # Tambahkan label cluster deskriptif
    detail_sekolah['Cluster Label'] = cluster_labels[cluster_pilihan]

    # Tampilkan tabel
    st.dataframe(detail_sekolah.reset_index(drop=True))



    # ========================================

    # Analisis Sebaran Cluster dan Program Studi

    # ========================================
    # Judul Aplikasi
    st.title('📊 Analisis Sebaran Cluster dan Program Studi')

    # Container untuk filter di main area
    with st.container():
        st.subheader("🔍 Filter Data")
        
        # Membuat columns untuk filter
        col1, col2 = st.columns(2)
        
        # Filter Cluster
        with col1:
            # Mapping label deskriptif untuk klaster
            cluster_labels = {
                0: '0 - High Value Customers',
                1: '1 - Core Customers',
                2: '2 - Lost Customers'
            }

            # Buat daftar label yang akan ditampilkan di selectbox
            cluster_options = [cluster_labels[k] for k in sorted(cluster_labels.keys())]

            # Selectbox dengan label deskriptif
            cluster_label_pilihan = st.selectbox(
                "Pilih Cluster",
                cluster_options,
                key="cluster_filter"
            )

            # Konversi kembali ke nilai cluster asli (int)
            cluster_pilihan = int(cluster_label_pilihan.split(' - ')[0])
        
        # Filter Program Studi
        with col2:
            prodi_options = [
                'S1 Informatika', 'S1 Sistem Informasi', 'S1 Teknik Industri',
                'S1 Teknik Telekomunikasi', 'S1 Teknik Elektro',
                'S1 Bisnis Digital', 'S1 Teknik Komputer',
                'S1 Sains Data', 'S1 Teknologi Informasi',
                'S1 Rekayasa Perangkat Lunak', 'S1 Teknik Logistik'
            ]
            prodi_pilihan = st.selectbox(
                "Pilih Program Studi",
                prodi_options,
                key="prodi_filter"
            )

    # Filter data
    filtered_df = df[
        (df['Cluster'] == cluster_pilihan) & 
        (df[prodi_pilihan] > 0)
    ]

    # Hitung jumlah mahasiswa per sekolah
    sekolah_counts = filtered_df.groupby('Asal Sekolah').agg({
        prodi_pilihan: 'sum',
        'Kab/Kota Sekolah': 'first'  # Ambil kabupaten/kota pertama untuk sekolah yang sama
    }).reset_index()
    sekolah_counts.columns = ['Asal Sekolah', 'Jumlah Siswa', 'Kab/Kota Sekolah']

    # Urutkan berdasarkan jumlah siswa
    sekolah_counts = sekolah_counts.sort_values('Jumlah Siswa', ascending=False)

    # Tampilkan hasil
    st.header(f"🔍 Data Lengkap - Cluster {cluster_pilihan} - {prodi_pilihan}")

    if not sekolah_counts.empty:
        # Tampilkan metrik
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Sekolah", len(sekolah_counts))
        col2.metric("Total Mahasiswa", int(sekolah_counts['Jumlah Siswa'].sum()))
        
        # Hitung rata-rata siswa per sekolah
        avg_students = sekolah_counts['Jumlah Siswa'].mean()
        col3.metric("Rata-rata Siswa/Sekolah", f"{avg_students:.1f}")
        
        # Visualisasi 1: Distribusi Jumlah Siswa per Sekolah
        st.subheader("📈 Distribusi Jumlah Siswa per Sekolah")
        fig1 = px.histogram(sekolah_counts, x='Jumlah Siswa', 
                        nbins=10, 
                        title=f"Distribusi Jumlah Siswa {prodi_pilihan} (Cluster {cluster_pilihan})")
        st.plotly_chart(fig1, use_container_width=True)
        
        # Visualisasi 2: Sekolah dengan Siswa Terbanyak
        st.subheader("🏆 Top 10 Sekolah dengan Siswa Terbanyak")
        top_sekolah = sekolah_counts.head(10)
        fig2 = px.bar(top_sekolah, x='Asal Sekolah', y='Jumlah Siswa',
                    color='Jumlah Siswa',
                    hover_data=['Kab/Kota Sekolah'],
                    title=f"Top 10 Sekolah untuk {prodi_pilihan} (Cluster {cluster_pilihan})")
        fig2.update_layout(xaxis_title="Sekolah", yaxis_title="Jumlah Siswa")
        st.plotly_chart(fig2, use_container_width=True)
        
        # Tampilkan tabel data
        st.subheader("📋 Detail Data Sekolah")
        st.dataframe(
            sekolah_counts,
            column_config={
                "Asal Sekolah": "Nama Sekolah",
                "Kab/Kota Sekolah": "Kabupaten/Kota",
                "Jumlah Siswa": st.column_config.NumberColumn("Jumlah Siswa", format="%d")
            },
            hide_index=True,
            height=500
        )
        
        # Ekspor data
        st.download_button(
            label="📥 Download Data sebagai CSV",
            data=sekolah_counts.to_csv(index=False).encode('utf-8'),
            file_name=f"cluster_{cluster_pilihan}_{prodi_pilihan.replace(' ', '_')}.csv",
            mime='text/csv'
        )

         # ========================================

        # Data Jalur Daftar per Asal Sekolah
    
        # ========================================
        # Data Lengkap Jalur Daftar per Sekolah
        st.header("🔍 Data Jalur Daftar per Asal Sekolah")

        # Filter Asal Sekolah
        sekolah_options = sorted(df['Asal Sekolah'].unique())
        sekolah_pilihan = st.selectbox(
            "Pilih Asal Sekolah",
            sekolah_options,
            key="sekolah_filter"
        )

        # Filter data berdasarkan sekolah yang dipilih
        filtered_df = df[df['Asal Sekolah'] == sekolah_pilihan]

        # Ambil semua jalur daftar yang dipilih oleh sekolah ini
        jalur_terpilih = []
        for jalur in [
            "Jalur Rapor", "Jalur Mandiri Rapor II", "SELEKSI TELKOM UNIVERSITY SURABAYA", 
            "Jalur Unggulan", "Jalur UTBK", "Jalur Mandiri Rapor", "Beasiswa SNBP", 
            "JALUR BEASISWA", "Jalur Undangan", "Mandiri Rapor", "Beasiswa SNBT", 
            "Jalur CBT", "JAR (Jalur Akademik) III", "APERTI BUMN", "Jalur Prioritas", 
            "Jalur UTBK 2", "JAR (Jalur Akademik Rapor)", "JAR (Jalur Akademik Rapor) II", 
            "Jalur Prestasi Akademik (JPA) 2", "Jalur Prestasi Akademik (JPA) 2 Tahap 2", 
            "JUP Tel-U (Jalur Undangan Prioritas Tel-U)", "Beasiswa Aperti BUMN", 
            "Jalur Undangan Prioritas", "SMK BISA", "UTG 1", "Mandiri Rapor III", 
            "Beasiswa SORA (Seni dan Olahraga)", "MA dan PP Unggulan", "Beasiswa Guru", 
            "Jalur Telkom Campus", "JBT (Jalur Beasiswa Telkom) II", "Mandiri Rapor II", 
            "Beasiswa Guru dan Dosen", "Beasiswa Natuna", "OPES", "MA & PP", 
            "BEASISWA PRESTASI", "USM 1", "Jalur Sains Data Teknik Logistik", 
            "Digital Competency Scholarship", "Jalur OPES 2", "JBT (Jalur Beasiswa Telkom)", 
            "Telkom School (One Pipe Education System) Tahap 2", "CBT", "Jalur Professional", 
            "Jalur Alih Jenjang Reguler", "USM 2", "Jalur Telkom School", 
            "Ekstensi D3 ke S1 - IV", "OPES 10 BESAR", "Jalur Alih Jenjang Professional", 
            "Ekstensi D3 ke S1 -V", "Ekstensi D3 ke S1", "Jalur Professional (Kelas Malam)", 
            "Ekstensi D3 ke S1 - III", "DAILY ONSITE TEST", "Jalur Alih Jenjang", 
            "Transfer", "Executive (Karyawan)", "Jalur Rapor REK", 
            "Tel-U X Masuk PTN Kampus Surabaya", "Tel-U Preneur", 
            "JUP (Jalur Undangan Prioritas)", "Jalur Ekstensi D3 ke S1", 
            "Jalur Kemitraan", "Jalur Alih Jenjang Professional (Kelas Malam)", 
            "Beasiswa Dies natalis", "Digital Competency Scholarship II", 
            "Beasiswa Dies Natalis."
        ]:
            if jalur in filtered_df.columns and filtered_df[jalur].sum() > 0:
                jalur_terpilih.append(jalur)

        # Buat dataframe hasil
        result_df = pd.DataFrame({
            'Jalur Daftar': jalur_terpilih,
            'Jumlah Siswa': [filtered_df[jalur].sum() for jalur in jalur_terpilih]
        })

        # Tampilkan informasi sekolah
        st.subheader(f"Informasi Sekolah: {sekolah_pilihan}")
        kab_kota = filtered_df['Kab/Kota Sekolah'].iloc[0] if not filtered_df.empty else "-"
        st.write(f"Kabupaten/Kota: {kab_kota}")
        # Tampilkan cluster sekolah jika ada kolom cluster
        if 'Cluster' in filtered_df.columns:
            if not filtered_df.empty:
                cluster_number = filtered_df['Cluster'].mode()[0]
                cluster_label = {
                    0: "0 - High Value Customers",
                    1: "2 - Lost Customers",  
                    2: "1 - Core Customers"  
                }.get(cluster_number, "-")
                st.write(f"Cluster: {cluster_label}")
            else:
                st.write("Cluster: -")
        # Tampilkan tabel jalur daftar
        st.subheader("Daftar Jalur Pendaftaran")
        if not result_df.empty:
            col1, col2 = st.columns([2, 3])
            
            with col1:
                st.dataframe(
                    result_df.sort_values('Jumlah Siswa', ascending=False),
                    column_config={
                        "Jalur Daftar": st.column_config.TextColumn("Nama Jalur", width="medium"),
                        "Jumlah Siswa": st.column_config.NumberColumn("Jumlah Siswa", format="%d")
                    },
                    hide_index=True,
                    height=500
                )
            
            with col2:
                st.subheader("Visualisasi Hubungan Jalur-Siswa")
                
                # Heatmap distribusi hanya untuk sekolah yang dipilih
                st.markdown("**Heatmap Distribusi**")
                heatmap_data = df[df['Asal Sekolah'] == sekolah_pilihan][jalur_terpilih].sum().to_frame().T
                heatmap_data.index = [sekolah_pilihan]
                
                fig = px.imshow(heatmap_data,
                                labels=dict(x="Jalur Daftar", y="Asal Sekolah", color="Jumlah Siswa"),
                                color_continuous_scale='rainbow',
                                aspect="auto",
                                text_auto=True)
                
                fig.update_layout(
                    xaxis=dict(tickfont=dict(size=10)),
                    yaxis=dict(tickfont=dict(size=12))
                )
                    
                st.plotly_chart(fig, use_container_width=True)
                
                
        else:
            st.warning("Tidak ada data jalur pendaftaran untuk sekolah ini")
    
    # # Create cluster data   
    # cluster_data = [
    # {
    #     "Cluster": "0 - High Value Customers",
    #     "Jumlah Sekolah": "277 (12.08%)",
    #     "Recency": "1.48 (baru-baru ini sekitar 2023-2024)",
    #     "Frequency": "3.31 (3-4 tahun)",
    #     "Monetary": "4.16 (lebih dari 7 siswa)",
    #     "Strategi": """
    #     • Menawarkan program kemitraan khusus atau insentif.
    #     • Melibatkan sekolah dalam kegiatan promosi kampus. 
    #     • Melibatkan alumni dari sekolah tersebut untuk memperkuat bukti nyata 
    #     """
    # },
    # {
    #     "Cluster": "1 - Core Customers",
    #     "Jumlah Sekolah": "1,256 (54.78%)",
    #     "Recency": "1.62 (baru-baru ini sekitar 2023-2024)",
    #     "Frequency": "1.30 (1 tahun)",
    #     "Monetary": "1.14 (1-2 siswa)",
    #     "Strategi": """
    #     • Memberikan insentif pendaftar awal atau informasi beasiswa khusus.
    #     • Melakukan sosialisasi intensif tentang program studi dan beasiswa 
    #     • Mengirimkan brosur dan undangan seminar secara terstruktur.
    #     • Melibatkan alumni dari sekolah tersebut untuk memperkuat bukti nyata 
    #     """
    # },
    # {
    #     "Cluster": "2 - Lost Customers",
    #     "Jumlah Sekolah": "760 (33.14%)",
    #     "Recency": "3.51 (lama tidak berinteraksi sekitar tahun 2021-2022)",
    #     "Frequency": "1.12 (1 tahun)",
    #     "Monetary": "1.12 (1-2 siswa)",
    #     "Strategi": """
    #     • Mengirimkan informasi kampus terbaru
    #     • Merebranding ulang
    #     • •	Memberikan insentif promosi atau bentuk kerja sama khusus
    #     """
    # }
    # ]

    # # Convert to DataFrame
    # sp = pd.DataFrame(cluster_data)

    # # Display in Streamlit
    # st.title("📊 Analisis Cluster Sekolah")

    # with st.expander("🔍 Penjelasan Metrik", expanded=True):
    #     st.markdown("""
    #     - **Recency**: Semakin rendah semakin baru (tahun terakhir berkontribusi)
    #     - **Frequency**: Frekuensi tahun berkontribusi
    #     - **Monetary**: Jumlah siswa yang dikirim
    #     """)

    # # Custom styling
    # def color_cluster(row):
    #     if "High Value" in row["Cluster"]:
    #         return ['background-color: #FF3B30'] * len(row)
    #     elif "Core" in row["Cluster"]:
    #         return ['background-color: #0074D9'] * len(row)
    #     else:
    #         return ['background-color: #87CEFA'] * len(row)

    # styled_sp = sp.style.apply(color_cluster, axis=1)

    # # Display table
    # st.table(styled_sp)
