# TP1 : des listes à une API web

**Auteur :** Kane Salam (ENSAE, ISE3)

Ce dossier contient mon TP1 du cours de web scraping, fait deux fois : une fois en **Python** (notebook Jupyter) et une fois en **R** (R Markdown). Les deux versions répondent aux mêmes questions et donnent les mêmes résultats.

## Ce que fait le TP

1. **Interroger l'API de la Banque mondiale** pour récupérer deux indicateurs des huit pays de l'UEMOA (Bénin, Burkina Faso, Côte d'Ivoire, Guinée-Bissau, Mali, Niger, Sénégal, Togo) entre 2010 et 2023 :
   - la croissance du PIB réel (% par an) ;
   - l'inflation des prix à la consommation (% par an).
2. **Récupérer toutes les pages** de chaque réponse, en faisant une petite pause entre deux demandes pour ne pas surcharger le serveur.
3. **Transformer les réponses JSON en tableaux propres** (un pays et une année par ligne), puis les fusionner.
4. **Interroger l'API Open-Meteo** pour obtenir la météo de chaque jour à **Ziguinchor en 2022** (températures et pluie).
5. **Analyser les données** :
   - un tableau des statistiques de croissance par pays (moyenne, médiane, écart-type) ;
   - un graphique de la croissance de chaque pays année par année ;
   - un graphique de la pluie tombée chaque mois à Ziguinchor ;
   - un test de Spearman pour savoir si la croissance et l'inflation sont liées.
6. **Interpréter les résultats**, donner les limites de l'analyse et citer les sources.

## Contenu du dossier

```
.
├── TP1_Kane_Salam.ipynb   # version Python (notebook Jupyter)
├── TP1_Kane_Salam.Rmd     # version R (R Markdown)
├── data/
│   └── raw/               # vide au départ : les réponses brutes des API y sont enregistrées
├── figures/               # vide au départ : les graphiques y sont enregistrés
└── README.md
```

Les dossiers `data/raw/` et `figures/` sont **vides au départ**. Ils se remplissent tout seuls quand on exécute le notebook ou le fichier R Markdown :

| Dossier | Fichiers créés | Contenu |
|---|---|---|
| `data/raw/` | `wb_NY.GDP.MKTP.KD.ZG.json` | réponse brute de la Banque mondiale pour la croissance du PIB |
| `data/raw/` | `wb_FP.CPI.TOTL.ZG.json` | réponse brute de la Banque mondiale pour l'inflation |
| `data/raw/` | `weather.json` | réponse brute d'Open-Meteo pour la météo de Ziguinchor |
| `figures/` | `croissance_pib_python.png`, `pluie_par_mois_python.png` | graphiques produits par le notebook Python |
| `figures/` | `croissance_pib_r.png`, `pluie_par_mois_r.png` | graphiques produits par le fichier R Markdown |

Les deux versions écrivent les mêmes fichiers de données dans `data/raw/` : la dernière exécutée remplace l'autre.

## Comment exécuter

Il faut une connexion internet, car les données sont téléchargées à chaque exécution. Aucune clé d'API n'est nécessaire.

### Version Python

1. Installer les bibliothèques :

   ```bash
   pip install requests pandas matplotlib scipy jupyter
   ```

2. Ouvrir le notebook **depuis le dossier `TP1/`** (pour que les dossiers `data/raw/` et `figures/` soient trouvés) :

   ```bash
   cd TP1
   jupyter notebook TP1_Kane_Salam.ipynb
   ```

3. Exécuter toutes les cellules (menu *Run > Run All Cells*).

### Version R

1. Installer les packages, dans la console R :

   ```r
   install.packages(c("httr2", "jsonlite", "dplyr", "ggplot2", "rmarkdown"))
   ```

2. Ouvrir `TP1_Kane_Salam.Rmd` dans RStudio et cliquer sur **Knit**. On peut aussi lancer, depuis le dossier `TP1/` :

   ```bash
   cd TP1
   Rscript -e 'rmarkdown::render("TP1_Kane_Salam.Rmd")'
   ```

   Cela crée la page `TP1_Kane_Salam.html` avec le code, les résultats et les graphiques.

### En cas d'erreur « Timeout »

Si l'API de la Banque mondiale met plus de 30 secondes à répondre, une erreur « Timeout was reached » apparaît. Ce n'est pas un problème dans le code : il suffit de relancer l'exécution.

## Sources et licences

| Source | Utilisation | Licence |
|---|---|---|
| [Banque mondiale, World Development Indicators](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392) (API v2 : <https://api.worldbank.org/v2/>) | croissance du PIB (`NY.GDP.MKTP.KD.ZG`), inflation (`FP.CPI.TOTL.ZG`), PIB en dollars courants (`NY.GDP.MKTP.CD`, partie 1) | CC BY 4.0 |
| [Open-Meteo, Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) (données ERA5 de Copernicus) | météo de chaque jour à Ziguinchor en 2022 | CC BY 4.0 |
| [Open-Meteo, Geocoding API](https://open-meteo.com/en/docs/geocoding-api) (base GeoNames) | coordonnées de Ziguinchor | CC BY 4.0 |
