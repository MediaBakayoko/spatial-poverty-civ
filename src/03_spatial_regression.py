"""
03_spatial_regression.py - Modelisation econometrique spatiale de la pauvrete territoriale :
compare OLS (non spatial), SAR (Spatial Lag) et SEM (Spatial Error), pour repondre a la
question de recherche : la pauvrete d'un district est-elle influencee par la situation
socioeconomique de ses districts voisins ?

Sortie : reports/spatial_regression_comparison.csv, reports/spatial_regression_summary.txt
"""
import os
import numpy as np
import pandas as pd
import geopandas as gpd
from libpysal.weights import Queen
from spreg import OLS, ML_Lag, ML_Error

BASE = os.path.join(os.path.dirname(__file__), "..")
DATA_DIR = os.path.join(BASE, "data", "processed")
REPORT_DIR = os.path.join(BASE, "reports")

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

    y = pov[["pct_quintile_pauvre"]].values
    X = pov[["pct_electrifie", "pct_rural", "taille_menage_moyenne"]].values
    names_x = ["pct_electrifie", "pct_rural", "taille_menage_moyenne"]

    ols = OLS(y, X, w=w, name_y="pct_pauvre", name_x=names_x, spat_diag=True, moran=True)
    sar = ML_Lag(y, X, w=w, name_y="pct_pauvre", name_x=names_x)
    sem = ML_Error(y, X, w=w, name_y="pct_pauvre", name_x=names_x)

    print("=== OLS ===")
    print(f"R2 = {ols.r2:.3f}")
    print(f"Moran's I sur les residus OLS = {ols.moran_res[0]:.3f} (p={ols.moran_res[2]:.4f})")
    print("=== SAR ===")
    print(f"rho = {sar.rho:.3f}, pseudo-R2 = {sar.pr2:.3f}")
    print("=== SEM ===")
    print(f"lambda = {sem.lam:.3f}, pseudo-R2 = {sem.pr2:.3f}")

    comparison = pov[["district_nom", "pct_quintile_pauvre"]].copy()
    comparison["ols_predit"] = ols.predy.flatten()
    comparison["sar_predit"] = sar.predy.flatten()
    comparison["sem_predit"] = sem.predy.flatten()
    comparison.to_csv(os.path.join(REPORT_DIR, "spatial_regression_comparison.csv"), index=False)

    with open(os.path.join(REPORT_DIR, "spatial_regression_summary.txt"), "w", encoding="utf-8") as f:
        f.write("Modelisation econometrique spatiale - pauvrete territoriale, Cote d'Ivoire DHS 2021\n\n")
        f.write("Question de recherche : la pauvrete d'un district est-elle influencee par la\n")
        f.write("situation socioeconomique de ses districts voisins ?\n\n")
        f.write(f"OLS (non spatial) : R2 = {ols.r2:.3f}\n")
        f.write(f"  Moran's I sur les residus OLS = {ols.moran_res[0]:.3f} (p={ols.moran_res[2]:.4f})\n")
        f.write(f"  -> {'Autocorrelation residuelle significative : le modele OLS omet une structure spatiale importante.' if ols.moran_res[2] < 0.05 else 'Pas d autocorrelation residuelle significative detectee.'}\n\n")
        f.write(f"SAR (Spatial Lag Model) : rho = {sar.rho:.3f}, pseudo-R2 = {sar.pr2:.3f}\n")
        f.write(f"  -> Coefficient rho mesure l'effet direct du niveau de pauvrete moyen des districts\n")
        f.write(f"     voisins sur le district lui-meme (effet de contagion / diffusion spatiale).\n\n")
        f.write(f"SEM (Spatial Error Model) : lambda = {sem.lam:.3f}, pseudo-R2 = {sem.pr2:.3f}\n")
        f.write(f"  -> Coefficient lambda mesure l'autocorrelation spatiale des facteurs non\n")
        f.write(f"     observes (ex: qualite des infrastructures routieres, acces aux marches).\n\n")
        f.write(str(ols.summary))

    return comparison, ols, sar, sem


if __name__ == "__main__":
    run()
