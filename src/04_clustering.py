"""
04_clustering.py - Typologie des districts de Cote d'Ivoire par K-Means, a partir des
conditions de vie (pauvrete, electrification, ruralite, taille des menages), pour identifier
des profils territoriaux distincts.

Sortie : reports/district_clusters.csv, reports/figures/cluster_profiles.png
"""
import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(__file__), "..")
DATA_DIR = os.path.join(BASE, "data", "processed")
REPORT_DIR = os.path.join(BASE, "reports")
FIG_DIR = os.path.join(REPORT_DIR, "figures")


def run():
    pov = pd.read_csv(os.path.join(DATA_DIR, "poverty_by_district_civ.csv"))

    features = ["pct_quintile_pauvre", "pct_electrifie", "pct_rural", "taille_menage_moyenne"]
    X = StandardScaler().fit_transform(pov[features])

    # K=3 : teste visuellement coherent avec les 3 grands profils attendus (urbain aise,
    # rural pauvre, intermediaire)
    km = KMeans(n_clusters=3, random_state=42, n_init=10)
    pov["cluster"] = km.fit_predict(X)

    profile = pov.groupby("cluster")[features].mean()
    print(profile.round(1))

    # Nommer les clusters selon leur profil
    noms_clusters = {}
    for c in profile.index:
        if profile.loc[c, "pct_quintile_pauvre"] > 50:
            noms_clusters[c] = "Rural pauvre, faible acces aux services"
        elif profile.loc[c, "pct_electrifie"] > 85:
            noms_clusters[c] = "Urbain/peri-urbain aise"
        else:
            noms_clusters[c] = "Intermediaire"

    pov["profil_cluster"] = pov["cluster"].map(noms_clusters)
    print(pov[["district_nom", "profil_cluster"]].to_string(index=False))

    pov.to_csv(os.path.join(REPORT_DIR, "district_clusters.csv"), index=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    profile_norm = (profile - profile.mean()) / profile.std()
    profile_norm.T.plot(kind="bar", ax=ax)
    ax.set_title("Profils des 3 clusters territoriaux (valeurs standardisees)\nPauvrete, electrification, ruralite, taille des menages")
    ax.set_ylabel("Ecart-type par rapport a la moyenne nationale")
    ax.legend([noms_clusters[c] for c in profile.index], fontsize=8)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "cluster_profiles.png"), dpi=180)
    plt.close()

    return pov


if __name__ == "__main__":
    run()
