import matplotlib.pyplot as plt
import seaborn as sns

def plot_population_trend(df):
    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(df["Year"], df["Population"], marker="o")
    ax.set_title("Tren Populasi")
    ax.set_xlabel("Tahun")
    ax.set_ylabel("Populasi")
    ax.grid(True)
    return fig


def plot_population_distribution(df):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.histplot(df["Population"], bins=20, kde=True, ax=ax)
    ax.set_title("Distribusi Populasi")
    return fig


def plot_growth_comparison(df):
    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(df["Year"], df["Population"], label="Aktual")
    ax.plot(df["Year"], df["Simulated Population"], linestyle="--", label="Simulasi")
    ax.set_title("Aktual vs Simulasi")
    ax.legend()
    ax.grid(True)
    return fig
