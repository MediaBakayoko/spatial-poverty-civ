# Modelisation des inegalites territoriales de pauvrete. Cote d'Ivoire (econometrie spatiale)

## Problematique
La pauvrete d'un district est-elle influencee par la situation socioeconomique de ses districts
voisins ? Peut-on identifier des concentrations spatiales de pauvrete et mesurer des effets de
voisinage statistiquement robustes ?

## Donnees
Microdonnees individuelles DHS Cote d'Ivoire 2021 (DHS-8), menages, agregees par district (14
districts administratifs, limites GADM 4.1).

**Important - limite methodologique** : DHS ne fournit pas de mesure officielle de pauvrete
monetaire (contrairement a l'EHCVM/World Bank). Le **quintile de richesse DHS** (indice
composite d'actifs du menage : electricite, source d'eau, type de toilettes, biens durables...)
est utilise ici comme proxy du niveau de vie relatif. Ce n'est PAS un seuil de pauvrete
monetaire officiel : c'est un classement relatif a l'interieur de l'echantillon DHS, pas une
mesure absolue comparable a un seuil de pauvrete national.

## Methodes
1. **Autocorrelation spatiale globale** (Moran's I) et **locale** (LISA), pour tester et
   localiser les clusters de pauvrete.
2. **Regression econometrique spatiale** : OLS (non spatial), SAR (Spatial Lag Model), SEM
   (Spatial Error Model), pour quantifier l'effet de voisinage.
3. **Clustering K-Means** : typologie territoriale (3 profils).
4. **Cartographie** : clusters LISA, typologie K-Means.

## Resultats cles

**Autocorrelation spatiale confirmee** : Moran's I = 0,354 (p=0,006 sur 999 permutations) - la
pauvrete territoriale n'est PAS distribuee au hasard dans l'espace, elle forme des clusters
geographiques statistiquement significatifs.

**Clusters LISA significatifs (p<0,05)** :
- **High-High (pauvrete elevee entouree de pauvrete elevee)** : Montagnes, Woroba.
- **Low-Low (pauvrete faible entouree de pauvrete faible)** : Abidjan.
- L'ensemble du Nord-Ouest, Ouest et Centre-Ouest forme un vaste ensemble de pauvrete elevee
  contigue (Denguélé, Woroba, Savanes, Montagnes, Sassandra-Marahoué, Bas-Sassandra,
  ValléeduBandama), sans que tous ces districts individuellement atteignent la significativite
  statistique au seuil de 5% (sensible avec seulement 14 unites spatiales).
- Le Sud-Est (Abidjan, Lagunes, Comoé) forme un cluster distinct de pauvrete faible.

**Modelisation econometrique spatiale** :
- OLS (electrification, ruralite, taille du menage) : R2 = 0,915, residus sans autocorrelation
  spatiale significative (Moran's I residus = -0,055, p=0,72) - les covariables observees
  expliquent deja l'essentiel du pattern spatial.
- SAR : rho = 0,373 (effet de contagion directe entre districts voisins), pseudo-R2 = 0,941 -
  amelioration du pouvoir predictif par rapport a l'OLS.
- SEM : lambda = -0,257, pseudo-R2 = 0,915 - pas d'amelioration notable, l'autocorrelation
  residuelle structurelle est faible une fois les covariables incluses.

**Typologie territoriale (K-Means, 3 clusters)** :
- **Rural pauvre, faible acces aux services** : Denguélé, Woroba, Montagnes, Sassandra-Marahoué
  (48-64% de menages pauvres, electrification 47-69%).
- **Intermediaire** : Savanes, Gôh-Djiboua, Lacs, Lagunes, ValléeduBandama, Zanzan,
  Bas-Sassandra.
- **Urbain/peri-urbain aise** : Abidjan (5% pauvre), Yamoussoukro (21%), Comoé (27%),
  electrification 81-92%.

## Reponse a la question de recherche
Oui : la pauvrete d'un district est statistiquement liee a celle de ses voisins (Moran's I
significatif, coefficient SAR rho=0,373 significatif). Mais l'essentiel de cette correlation
spatiale s'explique par des facteurs observables partages regionalement (acces a
l'electricite, ruralite), pas par des facteurs non observes purement spatiaux (SEM lambda
faible) - ce qui oriente vers des politiques cible sur l'acces aux infrastructures plutot que
sur des mecanismes de diffusion territoriale non identifies.

## Limites
- 14 unites spatiales seulement : la puissance statistique de Moran's I et des modeles spatiaux
  augmente avec davantage d'unites. Une analyse au niveau region (31 unites, plus fin que
  district) ou une extension multi-pays serait plus robuste.
- Quintile de richesse DHS != pauvrete monetaire officielle (voir note ci-dessus).
- Avec seulement 14 unites spatiales, la significativite statistique individuelle des clusters
  LISA est sensible (seuls Montagnes, Woroba et Abidjan atteignent p<0,05) ; le pattern visuel
  plus large (Nord-Ouest/Ouest en pauvrete elevee, Sud-Est en pauvrete faible) reste neanmoins
  tres clair sur la carte.

## Reproductibilite
```bash
pip install -r requirements.txt
python src/01_prepare_data.py
python src/02_spatial_analysis.py
python src/03_spatial_regression.py
python src/04_clustering.py
python src/05_mapping.py
```

## Rapport scientifique
Voir [`ARTICLE.md`](ARTICLE.md) (francais) et [`ARTICLE_EN.md`](ARTICLE_EN.md) (anglais).

## Auteur
Media Marcel Bakayoko. Expert geomatique / donnees geospatiales & agricoles / GeoAI / Suivi-Evaluation.

## Licence des donnees
DHS Program : usage academique/recherche, redistribution des microdonnees individuelles
interdite (seules des donnees agregees par district sont versionnees ici). GADM 4.1 : usage non
commercial.
