# Migränetagebuch Dashboard

Ein einfaches Flask-Dashboard zur Visualisierung von Migränedaten.

## Features
- Zeigt Migräneintensität, Dauer und Stresslevel als interaktive Plotly-Diagramme.
- Datenbasis: `data/migraene_beispiel.csv`.

## Installation
```bash
git clone <dein-repo-link>
cd migraine-dashboard
pip install -r requirements.txt
```

## Starten
```bash
python app.py
```
Dann im Browser öffnen: `http://127.0.0.1:5000`

## Datenstruktur
Die CSV-Datei enthält:
- Datum
- Intensität
- Dauer (h)
- Medikament genommen
- Stresslevel
- Schlafqualität
- Wetter
- Hormonschwankungen

## Vorschläge für Erweiterungen
- Filter nach Datum oder Hormonschwankungen.
- Weitere Diagramme (z. B. Korrelationen).
- Deployment auf Render oder Heroku.
