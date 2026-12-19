# Résumeur de documents très longs (PDF / Word)

![CI](https://github.com/Lydia-meftah/LONG-summary-doc/actions/workflows/ci.yml/badge.svg)

Application **Flask** qui résume des documents **longs** (PDF, Word) — juridiques,
financiers, M&A — avec un modèle **Hugging Face Transformers** exécuté **en local**,
selon une méthode **map-reduce** (découpage en *chunks* → résumé de chaque chunk →
résumé des résumés). Accès protégé par authentification.

## Ce que ça démontre
- Chaîne NLP de résumé sur des docs trop longs pour un seul passage (chunking + map-reduce)
- Pipeline Hugging Face `transformers` en local (pas d'API externe)
- Extraction de texte PDF (PyPDF2) et Word (python-docx)
- App Flask avec authentification (HTTP Basic) et configuration par `.env`
- Prête à déployer (gunicorn, Render / Railway / Heroku)
- Tests automatisés (`unittest`) lancés en **CI** (GitHub Actions) ; modèle chargé en *lazy* (import rapide, testable sans télécharger le modèle)

## Stack
Python · Flask · Hugging Face Transformers · PyTorch · PyPDF2 · python-docx · gunicorn

## Installation (local)
```bash
git clone https://github.com/Lydia-meftah/LONG-summary-doc.git
cd LONG-summary-doc

python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env     # puis édite ADMIN_USER / ADMIN_PASS / SECRET_KEY
python app.py            # http://localhost:5000
```
Au premier lancement, le modèle Hugging Face se télécharge automatiquement.

## Variables d'environnement (`.env`)
| Clé          | Rôle                                    |
|--------------|-----------------------------------------|
| `ADMIN_USER` | identifiant de connexion                |
| `ADMIN_PASS` | mot de passe (à changer !)              |
| `SECRET_KEY` | clé de session Flask (valeur aléatoire) |

## Structure
```
app.py                 # app Flask : auth, extraction, chunking, résumé map-reduce
templates/             # index.html, results.html, 404.html
test_app.py            # tests unitaires (auth 401, 404, chunking)
.github/workflows/     # CI GitHub Actions
requirements.txt
.env.example
```

## Tests
```bash
python -m unittest discover
```
Les tests ne chargent pas le modèle (chargé en *lazy* via `get_summarizer()`),
ils sont donc rapides et tournent en CI à chaque push / PR.

## Déploiement
```bash
pip install -r requirements.txt
gunicorn app:app
```
Renseigne les variables d'environnement sur la plateforme et sers en HTTPS.

## Sécurité
Change les identifiants par défaut avant mise en ligne ; ne committe jamais `.env`.
