import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="World Population Simulation",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Simulasi Pertumbuhan Populasi Dunia")
st.markdown(
    """
    Aplikasi ini memungkinkan pengguna melakukan **What-If Analysis**
    terhadap pertumbuhan populasi dunia secara interaktif tanpa menyentuh kode.
    """
)

# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_data():
    df = pd.read_csv("world_population.csv")

    # Kolom tahun (sesuai dataset Kaggle World Population)
    year_cols = [
        "1970 Population", "1980 Population", "1990 Population",
        "2000 Population", "2010 Population", "2015 Population",
        "2020 Population", "2022 Population"
    ]

    # Ubah ke format long (Year, Population)
    df_long = df.melt(
        id_vars=["Country/Territory"],
        value_vars=year_cols,
        var_name="Year",
        value_name="Population"
    )

    # Bersihkan kolom Year → int
    df_long["Year"] = df_long["Year"].str.extract(r"(\d+)").astype(int)

    return df_long

df: pd.DataFrame = load_data()

# =========================
# SIDEBAR - PARAMETER
# =========================
st.sidebar.header("⚙️ Parameter Simulasi")

country_list = sorted(df["Country/Territory"].unique())
selected_country = st.sidebar.selectbox(
    "Pilih Negara",
    country_list
)

year_min = int(df["Year"].min())
year_max = int(df["Year"].max())

year_range = st.sidebar.slider(
    "Rentang Tahun",
    year_min,
    year_max,
    (2000, 2020)
)

growth_rate = st.sidebar.slider(
    "Laju Pertumbuhan Populasi (%)",
    min_value=-2.0,
    max_value=5.0,
    value=1.2,
    step=0.1
)

# =========================
# FILTER DATA
# =========================
filtered_df = df[
    (df["Country/Territory"] == selected_country) &
    (df["Year"] >= year_range[0]) &
    (df["Year"] <= year_range[1])
].copy()

filtered_df = filtered_df.sort_values("Year")

# =========================
# SIMULASI WHAT-IF
# =========================
filtered_df["Simulated Population"] = filtered_df["Population"].iloc[0]

for i in range(1, len(filtered_df)):
    filtered_df.iloc[i, filtered_df.columns.get_loc("Simulated Population")] = (
        filtered_df.iloc[i-1]["Simulated Population"] *
        (1 + growth_rate / 100)
    )

# =========================
# VISUALISASI
# =========================
st.subheader(f"📈 Grafik Populasi: {selected_country}")

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    filtered_df["Year"],
    filtered_df["Population"],
    label="Populasi Aktual",
    marker="o"
)

ax.plot(
    filtered_df["Year"],
    filtered_df["Simulated Population"],
    label="Hasil Simulasi",
    linestyle="--",
    marker="s"
)

ax.set_xlabel("Tahun")
ax.set_ylabel("Jumlah Populasi")
ax.set_title("Perbandingan Populasi Aktual vs Simulasi")
ax.legend()
ax.grid(True)

st.pyplot(fig)

# =========================
# METRIK RINGKASAN
# =========================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Populasi Awal",
        f"{int(filtered_df['Population'].iloc[0]):,}"
    )

with col2:
    st.metric(
        "Populasi Akhir (Simulasi)",
        f"{int(filtered_df['Simulated Population'].iloc[-1]):,}"
    )

with col3:
    delta = (
        filtered_df["Simulated Population"].iloc[-1]
        - filtered_df["Population"].iloc[-1]
    )
    st.metric(
        "Selisih Simulasi",
        f"{int(delta):,}"
    )

# =========================
# TABEL DATA
# =========================
st.subheader("📋 Data Simulasi")
st.dataframe(filtered_df)
