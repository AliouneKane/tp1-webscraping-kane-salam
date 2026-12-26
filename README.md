# Web scraping (ENSAE, ISE3) : mes TP

**Auteur :** Kane Salam

Ce dépôt regroupe mes TP du cours de web scraping. Chaque TP a son propre dossier, avec son README qui explique comment le lancer.

| Dossier | TP | En bref |
|---|---|---|
| [`TP1/`](TP1/) | TP1 : des listes à une API web | données de la Banque mondiale et d'Open-Meteo, en Python et en R |
| [`TP_FastAPI/`](TP_FastAPI/) | TP FastAPI (séance 3) | une petite API de bibliothèque rangée en dossiers |

```
.
├── TP1/
│   ├── TP1_Kane_Salam.ipynb   # version Python
│   ├── TP1_Kane_Salam.Rmd     # version R
│   ├── data/raw/              # réponses brutes des API (créées à l'exécution)
│   ├── figures/               # graphiques (créés à l'exécution)
│   └── README.md
├── TP_FastAPI/
│   ├── app/                   # schemas, utils, services, routers, main
│   ├── check.py               # vérification : python check.py
│   ├── TP_FastAPI_Kane_Salam.ipynb  # mon travail (énoncé + mes réponses)
│   ├── requirements.txt
│   └── README_FR.md
└── README.md
```

## TP FastAPI : lancer l'API

```
cd TP_FastAPI
pip install -r requirements.txt
python check.py                          # les quatre lignes affichent OK
python -m uvicorn app.main:app --reload  # puis http://127.0.0.1:8000/docs
```
