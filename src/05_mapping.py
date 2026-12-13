"""
05_mapping.py - Cartographie finale : clusters territoriaux K-Means par district.

Sortie : reports/maps/cluster_map.png
"""
import os
import geopandas as gpd
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(__file__), "..")
REPORT_DIR = os.path.join(BASE, "reports")
MAP_DIR = os.path.join(REPORT_DIR, "maps")
os.makedirs(MAP_DIR, exist_ok=True)

GADM_PATH = r"C:\Users\ASUS\demographic-ml-africa\data\raw\gadm_civ1\gadm41_CIV_1.json"

COLORS = {"Urbain/peri-urbain aise": "steelblue",
          "Intermediaire": "khaki",
          "Rural pauvre, faible acces aux services": "firebrick"}


def run():
    clusters = pd.read_csv(os.path.join(REPORT_DIR, "district_clusters.csv"))
    gdf = gpd.read_file(GADM_PATH)
    gdf = gdf.merge(clusters, left_on="NAME_1", right_on="district_nom", how="left")

    fig, ax = plt.subplots(figsize=(12, 12))
    for label, color in COLORS.items():
        sub = gdf[gdf["profil_cluster"] == label]
        if len(sub) > 0:
            sub.plot(ax=ax, color=color, edgecolor="black", linewidth=0.8, label=label)

    centroids = gdf.geometry.representative_point()
    for i, row in gdf.iterrows():
        ax.annotate(f"{row['NAME_1']}\n{row['pct_quintile_pauvre']:.0f}% pauvre", (centroids.iloc[i].x, centroids.iloc[i].y),
                    fontsize=6.5, fontweight="bold", ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.12", facecolor="white", alpha=0.85, edgecolor="none"))
    ax.set_title("Typologie territoriale par district (clustering K-Means)\nCote d'Ivoire, DHS 2021", fontweight="bold")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_axis_off()
    plt.tight_layout()
    plt.savefig(os.path.join(MAP_DIR, "cluster_map.png"), dpi=220, bbox_inches="tight")
    plt.close()
    print("Carte sauvegardee.")


if __name__ == "__main__":
    run()
