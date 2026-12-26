# Web scraping (ENSAE, ISE3) : mes TP

**Auteur :** Kane Salam

Ce dépôt regroupe mes TP du cours de web scraping. Chaque TP a son propre dossier et son propre README, qui explique en détail comment le lancer.

| Dossier | TP | En bref |
| --- | --- | --- |
| [`TP1/`](TP1/) | TP1 : des listes à une API web | récupérer des données sur des API publiques et les analyser, en Python et en R |
| [`TP_FastAPI/`](TP_FastAPI/) | TP FastAPI (séance 3) | construire sa propre API, rangée en dossiers |

## Structure du dépôt

```text
.
├── README.md                          # ce fichier : présentation générale
├── .gitignore
│
├── TP1/                               # TP1 : des listes à une API web
│   ├── README.md                      # détails du TP1
│   ├── TP1_Kane_Salam.ipynb           # version Python (notebook Jupyter)
│   ├── TP1_Kane_Salam.Rmd             # version R (R Markdown)
│   ├── data/raw/                      # réponses brutes des API (créées à l'exécution)
│   └── figures/                       # graphiques (créés à l'exécution)
│
└── TP_FastAPI/                        # TP FastAPI : une API de bibliothèque
    ├── README.md                      # détails du TP FastAPI
    ├── TP_FastAPI_Kane_Salam.ipynb    # mes réponses aux questions
    ├── app/
    │   ├── main.py                    # crée l'application et branche le router
    │   ├── schemas/book.py            # la forme d'un livre (BookIn, Book)
    │   ├── utils/text.py              # clean_text : nettoie les espaces
    │   ├── services/book_service.py   # le vrai travail sur les livres
    │   └── routers/books.py           # les endpoints et les codes de statut
    ├── check.py                       # vérifie les cinq étapes
    └── requirements.txt
```

## TP1 : des listes à une API web

J'interroge l'API de la **Banque mondiale** (croissance du PIB et inflation des huit pays de l'UEMOA, 2010-2023) et l'API **Open-Meteo** (météo de chaque jour à Ziguinchor en 2022). Les réponses JSON sont transformées en tableaux propres, puis analysées : statistiques par pays, graphiques et test de Spearman. Le TP est fait deux fois, une fois en Python et une fois en R, avec les mêmes résultats.

```bash
cd TP1
jupyter notebook TP1_Kane_Salam.ipynb                    # version Python
Rscript -e 'rmarkdown::render("TP1_Kane_Salam.Rmd")'     # version R
```

Il faut une connexion internet. Aucune clé d'API n'est nécessaire. Plus de détails dans [`TP1/README.md`](TP1/README.md).

## TP FastAPI : une API de bibliothèque

Cette fois, je construis ma propre API : elle gère une liste de livres (lister, lire, ajouter, supprimer). Le code est découpé en dossiers, chacun avec un seul rôle : le **schema** vérifie les données, le **service** fait le travail, le **router** reçoit les demandes et choisit le code de statut.

```bash
cd TP_FastAPI
pip install -r requirements.txt
python check.py                          # les quatre lignes affichent OK
python -m uvicorn app.main:app --reload  # puis http://127.0.0.1:8000/docs
```

Plus de détails dans [`TP_FastAPI/README.md`](TP_FastAPI/README.md).
