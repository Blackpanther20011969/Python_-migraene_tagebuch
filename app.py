from flask import Flask, render_template
import pandas as pd
import plotly.express as px

app = Flask(__name__)

# Daten laden
def load_data():
    df = pd.read_csv("data/migraene_beispiel.csv")
    df["Datum"] = pd.to_datetime(df["Datum"])
    return df

@app.route("/")
def dashboard():
    df = load_data()

    # Diagramme erstellen
    fig_intensity = px.line(df, x="Datum", y="Intensität", title="Migräneintensität")
    fig_duration = px.line(df, x="Datum", y="Dauer (h)", title="Migränedauer")
    fig_stress = px.line(df, x="Datum", y="Stresslevel", title="Stresslevel")

    charts = {
        "intensity": fig_intensity.to_html(full_html=False),
        "duration": fig_duration.to_html(full_html=False),
        "stress": fig_stress.to_html(full_html=False)
    }

    return render_template("dashboard.html", charts=charts)

if __name__ == "__main__":
    app.run(debug=True)
