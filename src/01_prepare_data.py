"""
01_prepare_data.py - Construit un jeu de donnees districal (14 districts, Cote d'Ivoire) de
conditions de vie et de pauvrete, a partir des microdonnees DHS 2021 deja traitees dans le
projet demographic-ml-africa (menages, femmes, enfants).

Pas de mesure officielle de pauvrete monetaire disponible dans DHS (contrairement a l'EHCVM) :
on utilise ici le quintile de richesse (indice d'actifs DHS) comme proxy du niveau de vie, en
etant explicite sur cette limite methodologique (quintile de richesse != pauvrete monetaire,
voir README).

Sortie : data/processed/poverty_by_district_civ.csv
"""
import os
import numpy as np
import pandas as pd

BASE = os.path.join(os.path.dirname(__file__), "..")
OUT_DIR = os.path.join(BASE, "data", "processed")
os.makedirs(OUT_DIR, exist_ok=True)

MENAGE_PATH = r"C:\Users\ASUS\demographic-ml-africa\data\processed\menage_summary.csv"

REGION_MAP_DHS_CIV = {
    1: "Abidjan", 2: "Yamoussoukro", 3: "Bas-Sassandra", 4: "Comoé", 5: "Denguélé",
    6: "Gôh-Djiboua", 7: "Lacs", 8: "Lagunes", 9: "Montagnes", 10: "Sassandra-Marahoué",
    11: "Savanes", 12: "ValléeduBandama", 13: "Woroba", 14: "Zanzan",
}


def run():
    m = pd.read_csv(MENAGE_PATH)

    agg = m.groupby("region").apply(
        lambda g: pd.Series({
            "n_menages": len(g),
            "pct_quintile_pauvre": (g["quintile_richesse"] <= 2).mean() * 100,
            "pct_quintile_riche": (g["quintile_richesse"] >= 4).mean() * 100,
            "pct_electrifie": np.average(g["electrifie"], weights=g["poids_menage"]) * 100,
            "pct_rural": (g["milieu"] == 2).mean() * 100,
            "taille_menage_moyenne": np.average(g["taille_menage"], weights=g["poids_menage"]),
        }), include_groups=False
    ).reset_index()

    agg["district_nom"] = agg["region"].map(REGION_MAP_DHS_CIV)
    agg["pays"] = "Cote d'Ivoire"
    agg["annee_enquete"] = 2021

    print(agg.sort_values("pct_quintile_pauvre", ascending=False).to_string(index=False))
    agg.to_csv(os.path.join(OUT_DIR, "poverty_by_district_civ.csv"), index=False)
    print(f"\n{len(agg)} districts sauvegardes.")
    return agg


if __name__ == "__main__":
    run()
