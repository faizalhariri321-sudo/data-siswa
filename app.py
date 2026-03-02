import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans

# ===============================
# CONFIG HALAMAN (Single Slide)
# ===============================
st.set_page_config(
    page_title="EduAnalytics - M. Faiz Al Hariri",
    page_icon="🚀",
    layout="wide"
)

# ===============================
# CSS DARK MASCULINE THEME
# ===============================
st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: white;
}

h1, h2, h3 {
    color: #3b82f6;
    font-weight: 900 !important;
}

div[data-testid="metric-container"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #1d4ed8;
    box-shadow: 0 4px 20px rgba(0, 123, 255, 0.2);
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}
</style>
""", unsafe_allow_html=True)

# ===============================
# LOAD DATA
# ===============================
@st.cache_data
def load_data():
    try:
        return pd.read_excel("data.xlsx")
    except:
        return None

df = load_data()

# ===============================
# HEADER
# ===============================
st.title("🚀 STUDENT PERFORMANCE INTELLIGENCE DASHBOARD")
st.markdown("**M. Faiz Al Hariri** | NIM: 06111382429077")
st.markdown("---")

if df is not None:

    soal_cols = [col for col in df.columns if "soal" in col.lower()]
    df["Skor_Total"] = df[soal_cols].sum(axis=1)

    # ===============================
    # KPI SECTION
    # ===============================
    k1, k2, k3, k4 = st.columns(4)

    k1.metric("Total Siswa", len(df))
    k2.metric("Rata-rata Skor", f"{df['Skor_Total'].mean():.2f}")
    k3.metric("Skor Tertinggi", df["Skor_Total"].max())
    k4.metric("Standar Deviasi", f"{df['Skor_Total'].std():.2f}")

    st.markdown("---")

    # ===============================
    # AI CLUSTERING
    # ===============================
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["Cluster"] = kmeans.fit_predict(df[soal_cols])

    cluster_map = {
        0: "High Performer",
        1: "Rising Talent",
        2: "Developing"
    }

    df["Kategori"] = df["Cluster"].map(cluster_map)

    # ===============================
    # VISUALISASI (1 SLIDE GRID)
    # ===============================
    col1, col2, col3 = st.columns(3)

    # Histogram
    with col1:
        st.subheader("Distribusi Skor")
        fig1 = px.histogram(
            df,
            x="Skor_Total",
            nbins=10,
            color_discrete_sequence=["#3b82f6"]
        )
        fig1.update_layout(
            plot_bgcolor="#0f172a",
            paper_bgcolor="#0f172a",
            font_color="white"
        )
        st.plotly_chart(fig1, use_container_width=True)

    # Rata-rata soal
    with col2:
        st.subheader("Rata-rata per Soal")
        rata_soal = df[soal_cols].mean().reset_index()
        rata_soal.columns = ["Soal", "Rata-rata"]

        fig2 = px.bar(
            rata_soal,
            x="Soal",
            y="Rata-rata",
            color="Rata-rata",
            color_continuous_scale="Blues"
        )
        fig2.update_layout(
            plot_bgcolor="#0f172a",
            paper_bgcolor="#0f172a",
            font_color="white",
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Pie clustering
    with col3:
        st.subheader("AI Student Segmentation")
        fig3 = px.pie(
            df,
            names="Kategori",
            hole=0.5,
            color_discrete_sequence=["#1d4ed8", "#3b82f6", "#60a5fa"]
        )
        fig3.update_layout(
            plot_bgcolor="#0f172a",
            paper_bgcolor="#0f172a",
            font_color="white"
        )
        st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")
    st.success("🔥 Dashboard 1 Slide – Clean, Powerful, Professional")

else:
    st.error("❌ File 'data.xlsx' tidak ditemukan! Pastikan file tersedia.")
