# Résumeur de longs documents

![CI](https://github.com/Lydia-meftah/LONG-summary-doc/actions/workflows/ci.yml/badge.svg)

Une application Flask qui résume des PDF et des Word trop longs pour passer en une seule fois dans un modèle. Le texte est découpé en morceaux, chaque morceau est résumé, puis les résumés sont résumés à leur tour (map-reduce).

Le modèle est `sshleifer/distilbart-cnn-12-6` et il tourne en local : les documents ne partent pas vers une API externe.

## Limites

- Le modèle a été entraîné sur des articles en anglais. Sur un document en français, le résumé est nettement moins fiable.
- Un PDF scanné ne donnera rien, car il n'y a pas d'OCR.

## Installation

```bash
git clone https://github.com/Lydia-meftah/LONG-summary-doc.git
cd LONG-summary-doc
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python app.py            # http://localhost:5000
```

Dans `.env`, remplace `ADMIN_USER`, `ADMIN_PASS` et `SECRET_KEY` avant toute mise en ligne. Le modèle se télécharge au premier résumé.

## Tests

```bash
python -m unittest discover
```

Ils vérifient l'authentification, la page 404 et le découpage, sans charger le modèle.
