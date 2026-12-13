# Post LinkedIn - brouillon en francais (a valider)

🗺️ LA PAUVRETE SE PROPAGE-T-ELLE ENTRE DISTRICTS VOISINS ? ECONOMETRIE SPATIALE EN COTE D'IVOIRE

Deuxieme projet de ma serie demographie spatiale / statistique bayesienne : apres la mortalite
infantile, je m'attaque aux inegalites territoriales de pauvrete.

🎯 La question : un district pauvre l'est-il parce que ses voisins le sont, ou est-ce une simple
coincidence geographique ? Les implications pour le ciblage des politiques publiques sont
directes.

📊 Methode : a partir des microdonnees DHS Cote d'Ivoire 2021 (14 districts), j'ai teste
l'autocorrelation spatiale (Moran's I, LISA) puis compare 3 modeles econometriques (OLS, SAR,
SEM) pour isoler l'effet de voisinage.

📌 Resultats :
• Moran's I = 0,354 (p=0,006) : la pauvrete N'EST PAS distribuee au hasard dans l'espace
• Un vaste cluster de pauvrete elevee couvre tout le Nord-Ouest/Ouest (Denguélé, Woroba,
  Montagnes, Sassandra-Marahoué), un cluster distinct de pauvrete faible couvre le Sud-Est
  (Abidjan, Lagunes, Comoé)
• MAIS : les residus du modele OLS (sans structure spatiale) n'ont pas d'autocorrelation
  significative une fois l'electrification et la ruralite incluses - la correlation spatiale
  observee s'explique par des facteurs structurels partages, pas par une "contagion" mysterieuse

💡 Implication concrete : investir dans l'electrification et les infrastructures rurales du
Nord-Ouest aura un effet plus direct sur la pauvrete territoriale qu'une approche qui ignorerait
ces facteurs structurels communs.

⚠️ Precision methodologique : le quintile de richesse DHS n'est pas une mesure de pauvrete
monetaire officielle (qui necessiterait une enquete EHCVM) - c'est un classement relatif, point
important pour ne pas confondre les deux.

💻 Code complet, methodologie et cartes en open-source :
🔗 https://github.com/MediaBakayoko/spatial-poverty-civ

#GeoAI #EconometrieSpatiale #Pauvrete #DemographieSpatiale #Afrique #DataScience #DHS #Geographie
