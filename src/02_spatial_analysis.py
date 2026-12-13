"""
02_spatial_analysis.py - Analyse spatiale exploratoire de la pauvrete territoriale en Cote
d'Ivoire : autocorrelation spatiale globale (Moran's I) et locale (LISA), question de recherche
"la pauvrete d'un district est-elle influencee par celle de ses voisins ?".

Sortie : reports/moran_results.txt, reports/figures/moran_scatterplot.png,
         reports/maps/lisa_clusters.png
"""
import os
import numpy as np
import pandas as pd
import geopandas as gpd
import libpysal
from libpysal.weights import Queen
from esda.moran import Moran, Moran_Local
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(__file__), "..")
DATA_DIR = os.path.join(BASE, "data", "processed")
REPORT_DIR = os.path.join(BASE, "reports")
FIG_DIR = os.path.join(REPORT_DIR, "figures")
MAP_DIR = os.path.join(REPORT_DIR, "maps")
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(MAP_DIR, exist_ok=True)

GADM_PATH = r"C:\Users\ASUS\demographic-ml-africa\data\raw\gadm_civ1\gadm41_CIV_1.json"


def run():
    pov = pd.read_csv(os.path.join(DATA_DIR, "poverty_by_district_civ.csv"))
    gdf = gpd.read_file(GADM_PATH).sort_values("NAME_1").reset_index(drop=True)
    pov = pov.set_index("district_nom").reindex(gdf["NAME_1"])
    pov.index.name = "district_nom"
    pov = pov.reset_index()
    assert pov["district_nom"].tolist() == gdf["NAME_1"].tolist(), "desalignement"

    w = Queen.from_dataframe(gdf, use_index=False)
    w.transform = "r"

    y = pov["pct_quintile_pauvre"].values

    # Moran's I global : la pauvrete est-elle spatialement autocorrelee au niveau national ?
    moran = Moran(y, w, permutations=999)
    print(f"Moran's I (% quintile pauvre) = {moran.I:.3f}, p-value (permutation) = {moran.p_sim:.4f}")

    # Moran local (LISA) : quels districts specifiques forment des clusters significatifs ?
    moran_loc = Moran_Local(y, w, permutations=999)
    quadrant_labels = {1: "High-High (pauvrete elevee entouree de pauvrete)",
                        2: "Low-High (pauvrete faible entouree de pauvrete elevee)",
                        3: "Low-Low (pauvrete faible entouree de pauvrete faible)",
                        4: "High-Low (pauvrete elevee entouree de pauvrete faible)"}
    pov["lisa_quadrant"] = moran_loc.q
    pov["lisa_quadrant_label"] = pov["lisa_quadrant"].map(quadrant_labels)
    pov["lisa_significatif"] = moran_loc.p_sim < 0.05

    with open(os.path.join(REPORT_DIR, "moran_results.txt"), "w", encoding="utf-8") as f:
        f.write("Analyse d'autocorrelation spatiale - pauvrete territoriale, Cote d'Ivoire\n\n")
        f.write(f"Moran's I global (% quintile pauvre) = {moran.I:.3f}\n")
        f.write(f"p-value (999 permutations) = {moran.p_sim:.4f}\n")
        f.write(f"Interpretation : {'autocorrelation spatiale positive significative' if moran.p_sim < 0.05 and moran.I > 0 else 'pas d autocorrelation spatiale significative detectee'}\n\n")
        f.write("Clusters LISA par district :\n")
        f.write(pov[["district_nom", "pct_quintile_pauvre", "lisa_quadrant_label", "lisa_significatif"]].to_string(index=False))

    print(pov[["district_nom", "pct_quintile_pauvre", "lisa_quadrant_label", "lisa_significatif"]].to_string(index=False))

    # Scatterplot de Moran
    y_std = (y - y.mean()) / y.std()
    wy_std = libpysal.weights.lag_spatial(w, y_std)
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.scatter(y_std, wy_std, color="steelblue", edgecolor="black")
    for i, name in enumerate(pov["district_nom"]):
        ax.annotate(name, (y_std[i], wy_std[i]), fontsize=7)
    ax.axhline(0, color="grey", linestyle="--", linewidth=0.8)
    ax.axvline(0, color="grey", linestyle="--", linewidth=0.8)
    m, b = np.polyfit(y_std, wy_std, 1)
    ax.plot(y_std, m * y_std + b, color="firebrick", linewidth=2)
    ax.set_xlabel("% quintile pauvre (standardise)")
    ax.set_ylabel("Moyenne spatiale des districts voisins (standardisee)")
    ax.set_title(f"Scatterplot de Moran. I = {moran.I:.3f} (p={moran.p_sim:.3f})\nPauvrete territoriale, Cote d'Ivoire DHS 2021")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "moran_scatterplot.png"), dpi=180)
    plt.close()

    # Carte LISA
    gdf_merged = gdf.merge(pov, left_on="NAME_1", right_on="district_nom")
    colors = {"High-High (pauvrete elevee entouree de pauvrete)": "firebrick",
              "Low-High (pauvrete faible entouree de pauvrete elevee)": "lightblue",
              "Low-Low (pauvrete faible entouree de pauvrete faible)": "steelblue",
              "High-Low (pauvrete elevee entouree de pauvrete faible)": "orange"}
    fig, ax = plt.subplots(figsize=(12, 12))
    for label, color in colors.items():
        sub = gdf_merged[gdf_merged["lisa_quadrant_label"] == label]
        if len(sub) > 0:
            sub.plot(ax=ax, color=color, edgecolor="black", linewidth=0.8, label=label.split(" (")[0])
    others = gdf_merged[~gdf_merged["lisa_quadrant_label"].isin(colors.keys())]
    centroids = gdf_merged.geometry.representative_point()
    for i, row in gdf_merged.iterrows():
        sig = "*" if row["lisa_significatif"] else ""
        ax.annotate(f"{row['NAME_1']}{sig}", (centroids.iloc[i].x, centroids.iloc[i].y), fontsize=7,
                    fontweight="bold", ha="center",
                    bbox=dict(boxstyle="round,pad=0.12", facecolor="white", alpha=0.85, edgecolor="none"))
    ax.set_title("Clusters LISA (autocorrelation spatiale locale) - pauvrete territoriale\n"
                  "Cote d'Ivoire, DHS 2021. * = significatif (p<0.05)", fontweight="bold")
    ax.legend(loc="lower left", fontsize=8)
    ax.set_axis_off()
    plt.tight_layout()
    plt.savefig(os.path.join(MAP_DIR, "lisa_clusters.png"), dpi=200, bbox_inches="tight")
    plt.close()

    return pov, moran


if __name__ == "__main__":
    run()
