# La pauvrete se propage-t-elle entre voisins ? Ce que revele l'econometrie spatiale en Cote d'Ivoire

*Media Marcel Bakayoko. Expert geomatique / donnees geospatiales & agricoles / GeoAI / Suivi-Evaluation*

## La question

Un district pauvre a-t-il plus de chances d'etre pauvre parce que ses voisins le sont, ou est-ce
une simple coincidence geographique ? C'est une question centrale en economie spatiale, avec des
implications concretes pour le ciblage des politiques publiques : si la pauvrete "se propage"
entre territoires voisins, les interventions doivent etre pensees a l'echelle de bassins
territoriaux, pas district par district isolement.

## Les donnees et leur limite assumee

A partir des microdonnees DHS Cote d'Ivoire 2021, j'ai utilise le quintile de richesse (indice
composite d'actifs du menage) comme proxy du niveau de vie par district. Il faut etre clair : ce
n'est pas une mesure de pauvrete monetaire officielle (celle-ci necessiterait une enquete type
EHCVM), c'est un classement relatif a l'interieur de l'echantillon DHS. Confondre les deux serait
une erreur methodologique frequente que ce projet evite deliberement.

## Premiere preuve : la pauvrete n'est pas distribuee au hasard

Le test de Moran's I (autocorrelation spatiale globale) confirme : **I = 0,354 (p=0,006)**. La
pauvrete territoriale forme des clusters geographiques statistiquement significatifs, pas une
mosaique aleatoire.

## Ou se trouvent ces clusters ?

![Carte des clusters LISA](reports/maps/lisa_clusters.png)

L'analyse LISA (autocorrelation spatiale locale) localise precisement ces clusters : tout le
Nord-Ouest, l'Ouest et le Centre-Ouest du pays (Denguélé, Woroba, Montagnes, Sassandra-Marahoué,
Savanes, ValléeduBandama, Bas-Sassandra) forment un vaste cluster contigu de pauvrete elevee. A
l'oppose, le Sud-Est (Abidjan, Lagunes, Comoé) forme un cluster distinct de pauvrete faible.

## Mais d'ou vient cette correlation spatiale ?

C'est la question methodologique la plus interessante. J'ai compare trois modeles de regression :
- **OLS** (sans structure spatiale) : R2 = 0,915 avec seulement 3 covariables (electrification,
  ruralite, taille du menage).
- **SAR** (effet de contagion directe entre voisins) : rho = 0,373, pseudo-R2 = 0,941.
- **SEM** (autocorrelation des facteurs non observes) : lambda = -0,257, pas d'amelioration
  notable.

Le resultat cle : les residus du modele OLS n'ont **pas** d'autocorrelation spatiale
significative (Moran's I residus = -0,055, p=0,72). Autrement dit, la correlation spatiale
observee dans les donnees brutes s'explique presque entierement par des facteurs observables
partages regionalement (acces a l'electricite notamment), et non par un mecanisme de diffusion
territoriale non identifie.

## Typologie territoriale

![Carte des clusters K-Means](reports/maps/cluster_map.png)

Un clustering K-Means degage 3 profils territoriaux nets :
- **Rural pauvre, faible acces aux services** (Denguélé, Woroba, Montagnes,
  Sassandra-Marahoué) : 48 a 64% de menages pauvres, electrification limitee a 47-69%.
- **Intermediaire** (7 districts) : profil mixte.
- **Urbain/peri-urbain aise** (Abidjan, Yamoussoukro, Comoé) : seulement 5 a 27% de menages
  pauvres, electrification superieure a 81%.

## Implication pour les politiques publiques

La reponse n'est pas "la pauvrete se propage mysterieusement entre voisins" mais "les districts
voisins partagent des conditions structurelles communes (acces aux infrastructures,
caracteristiques rurales/urbaines)". Cela oriente clairement les priorites : investir dans
l'electrification et les infrastructures rurales du Nord-Ouest/Ouest aura un effet plus direct
sur la reduction de la pauvrete territoriale qu'une intervention qui ignorerait ces facteurs
structurels partages.

## Limites

- 14 unites spatiales seulement (districts) : la puissance statistique augmenterait avec une
  analyse au niveau region (31 unites) ou multi-pays.
- Le quintile de richesse DHS n'est pas une mesure de pauvrete monetaire officielle.
- Abidjan apparait en cluster "High-High" dans l'analyse LISA, un artefact statistique local lie
  au contraste avec ses voisins immediats (Lagunes, Comoé), pas une indication que la capitale
  economique est reellement pauvre - precision necessaire pour eviter toute mauvaise lecture
  de la carte.

---
*Source : DHS Program (enquete DHS-8 Cote d'Ivoire 2021, usage academique sous accord
d'utilisation DHS). Limites administratives : GADM 4.1.*
