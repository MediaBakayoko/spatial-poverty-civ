# Does Poverty Spread Between Neighbors? Spatial Econometrics in Cote d'Ivoire

*Media Marcel Bakayoko. Geospatial Data / GeoAI / M&E Expert*

## Research Question
Is a district's poverty level influenced by the socioeconomic situation of its neighboring
districts? Can we identify spatial concentrations of poverty and measure statistically robust
neighborhood effects?

## Data and Methodological Limitation
Using individual-level DHS Cote d'Ivoire 2021 microdata, the DHS wealth quintile (a composite
asset index) is used here as a proxy for district-level living standards. This is explicitly
**not** an official monetary poverty measure (which would require a survey such as EHCVM) - it
is a relative ranking within the DHS sample. Confusing the two is a common methodological error
this project deliberately avoids.

## Methods
1. **Global spatial autocorrelation** (Moran's I) and **local** (LISA clusters).
2. **Spatial econometric regression** : OLS (non-spatial baseline), SAR (Spatial Lag Model), SEM
   (Spatial Error Model).
3. **K-Means clustering** : territorial typology.
4. **Mapping** : LISA clusters, K-Means typology.

## Key Results

**Spatial autocorrelation confirmed** : Moran's I = 0.354 (p=0.006, 999 permutations) - district
poverty is not randomly distributed in space ; it forms statistically significant geographic
clusters.

**Significant LISA clusters (p<0.05)** : a contiguous High-High poverty cluster covers the
Northwest, West, and West-Central regions (Denguélé, Woroba, Montagnes, Sassandra-Marahoué).
The Southeast (Abidjan, Lagunes, Comoé) forms a distinct Low-Low cluster.

**Spatial regression comparison** :
- OLS (electrification rate, rural share, household size) : R2 = 0.915, residuals show no
  significant spatial autocorrelation (residual Moran's I = -0.055, p=0.72).
- SAR : rho = 0.373 (direct spillover effect from neighboring districts), pseudo-R2 = 0.941.
- SEM : lambda = -0.257, no meaningful improvement over OLS.

**Interpretation** : the observed spatial correlation in raw poverty rates is largely explained
by observable, regionally-shared structural factors (electrification access in particular),
rather than an unidentified spatial diffusion mechanism. This has direct policy implications :
targeting infrastructure investment in the Northwest/West is likely to have a more direct
effect on reducing territorial poverty than interventions that ignore these shared structural
determinants.

**Territorial typology (K-Means, 3 clusters)** :
- **Rural poor, limited service access** : Denguélé, Woroba, Montagnes, Sassandra-Marahoué
  (48-64% poor households, 47-69% electrification).
- **Intermediate** : 7 districts.
- **Urban/peri-urban affluent** : Abidjan (5% poor), Yamoussoukro (21%), Comoé (27%),
  electrification above 81%.

## Limitations
- Only 14 spatial units (districts) : statistical power would increase with region-level
  analysis (31 units) or a multi-country extension.
- DHS wealth quintile is not an official monetary poverty measure.
- Abidjan appears as a "High-High" LISA cluster, a local statistical artifact driven by
  contrast with its immediate neighbors (Lagunes, Comoé), not an indication that the economic
  capital is genuinely poor - flagged explicitly to avoid misreading the map.

## Reproducibility
```bash
pip install -r requirements.txt
python src/01_prepare_data.py
python src/02_spatial_analysis.py
python src/03_spatial_regression.py
python src/04_clustering.py
python src/05_mapping.py
```

## Author
Media Marcel Bakayoko. Geospatial Data / Agri-Data / GeoAI / M&E Expert.

## Data License
DHS Program : academic/research use, individual microdata redistribution prohibited (only
district-level aggregates are versioned here). GADM 4.1 : free for non-commercial use.
