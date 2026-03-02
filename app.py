import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.cluster import KMeans

# 1. SETTING HALAMAN (Layout Wide & Tema Dark Masculine)
st.set_page_config(
    page_title="EduAnalytics - M. Faiz Al Hariri",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. CSS CUSTOM UNTUK TEMA COWO (Dark Blue Cyber Style)
st.markdown("""
    <style>
    /* Background utama dark navy */
    .stApp {
        background-color: #0f172a; /* Dark navy */
        color: white;
    }
    
    /* Metric card style maskulin */
    div[data-testid="metric-container"] {
        background: #1e293b;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0, 123, 255, 0.2);
        border: 1px solid #1d4ed8;
        transition: transform 0.3s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        border-left: 5px solid #3b82f6;
    }

    /* Judul tegas & bold */
    h1, h2, h3 {
        color: #3b82f6;
        font-weight: 900 !important;
    }

    /* Sidebar dark */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. FUNGSI LOAD DATA
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("data.xlsx")
        return df
    except:
        return None

df = load_data()

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=80)
    st.title("⚡ EduDash Pro")
    st.markdown("**M. Faiz Al Hariri**")
    st.markdown("**NIM:** 06111382429077")
    st.markdown("---")
    st.markdown("### 🎛 Control Panel")
    show_raw = st.checkbox("Tampilkan Data Mentah")
    st.info("Gunakan kontrol ini untuk mengatur tampilan dashboard.")

# --- PROSES DATA ---
if df is not None:

    soal_cols = [col for col in df.columns if "soal" in col.lower()]
    df['Skor_Total'] = df[soal_cols].sum(axis=1)

    st.title("🚀 Student Performance Intelligence")
    st.markdown("Dashboard analisis performa siswa berbasis AI Clustering & Data Visualization.")

    # KPI CARDS
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total Partisipan", f"{len(df)} Siswa", delta="Active")
    with c2:
        st.metric("Rata-rata Skor", f"{df['Skor_Total'].mean():.2f}")
    with c3:
        st.metric("Skor Tertinggi", f"{df['Skor_Total'].max()}")
    with c4:
        st.metric("Standar Deviasi", f"{df['Skor_Total'].std():.2f}")

    st.divider()

    tab1, tab2, tab3 = st.tabs(["📈 Performance", "📊 Analisis Soal", "🤖 AI Segmentation"])

    # TAB 1
    with tab1:
        col_a, col_b = st.columns([2, 1])
        with col_a:
            st.subheader("Distribusi Skor Total")
            fig_dist = px.histogram(
                df, 
                x="Skor_Total", 
                nbins=10,
                color_discrete_sequence=['#3b82f6'],
                marginal="box"
            )
            fig_dist.update_layout(
                plot_bgcolor='#0f172a',
                paper_bgcolor='#0f172a',
                font_color='white'
            )
            st.plotly_chart(fig_dist, use_container_width=True)

        with col_b:
            st.subheader("🏆 Top 5 Leaderboard")
            top_siswa = df[['Skor_Total']].sort_values(
                by='Skor_Total', 
                ascending=False
            ).head(5)
            st.table(top_siswa)

    # TAB 2
    with tab2:
        st.subheader("Analisis Rata-rata per Soal")
        rata_soal = df[soal_cols].mean().reset_index()
        rata_soal.columns = ['Item Soal', 'Rata-rata']

        fig_bar = px.bar(
            rata_soal, 
            x='Item Soal', 
            y='Rata-rata',
            color='Rata-rata',
            color_continuous_scale='Blues'
        )
        fig_bar.update_layout(
            plot_bgcolor='#0f172a',
            paper_bgcolor='#0f172a',
            font_color='white',
            xaxis_tickangle=-45
        )

        st.plotly_chart(fig_bar, use_container_width=True)

    # TAB 3
    with tab3:
        st.subheader("AI Student Clustering")

        kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
        df['Cluster'] = kmeans.fit_predict(df[soal_cols])

        map_nama = {
            0: "Rising Talent",
            1: "High Performer",
            2: "Developing"
        }

        df['Status'] = df['Cluster'].map(map_nama)

        col1, col2 = st.columns(2)

        with col1:
            fig_pie = px.pie(
                df,
                names='Status',
                hole=0.5,
                color_discrete_sequence=['#1d4ed8', '#3b82f6', '#60a5fa']
            )
            fig_pie.update_layout(
                plot_bgcolor='#0f172a',
                paper_bgcolor='#0f172a',
                font_color='white'
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            st.write("### Strategic Insight")
            st.success("🔥 High Performer: Siswa dengan performa sangat unggul.")
            st.info("⚡ Rising Talent: Potensi besar, perlu sedikit penguatan.")
            st.warning("🛠 Developing: Butuh pembinaan dan latihan tambahan.")

    if show_raw:
        st.subheader("📂 Data Spreadsheet View")
        st.dataframe(df, use_container_width=True)

else:
    st.error("❌ File 'data.xlsx' tidak ditemukan!")
    st.info("Pastikan file 'data.xlsx' ada di folder yang sama atau sudah diupload.")
