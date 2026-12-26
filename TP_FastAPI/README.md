# TP FastAPI : une API de bibliothèque rangée en dossiers

**Auteur :** Kane Salam (ENSAE, ISE3)

Une petite API qui gère une liste de livres. Le code est découpé en dossiers, chacun avec un seul rôle. Mes réponses aux questions sont dans **TP_FastAPI_Kane_Salam.ipynb**.

## Contenu du dossier

```
.
├── app/
│   ├── schemas/book.py           # Q1 : la forme d'un livre (BookIn, Book)
│   ├── utils/text.py             # Q2 : clean_text, nettoie les espaces
│   ├── services/book_service.py  # Q3 : le vrai travail sur les livres
│   ├── routers/books.py          # Q4 : les endpoints et les codes de statut
│   └── main.py                   # Q5 : crée l'application et branche le router
├── check.py                      # vérifie les cinq étapes
├── requirements.txt
├── TP_FastAPI_Kane_Salam.ipynb   # mes réponses
└── README.md
```

## Comment lancer

Depuis ce dossier (macOS ou Linux) :

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Vérifier le travail : `python check.py` (les quatre lignes affichent OK).

Lancer l'API : `python -m uvicorn app.main:app --reload`, puis ouvrir http://127.0.0.1:8000/docs.
