# app.py
from flask import Flask, render_template
import pandas as pd

# Crear la instancia de la aplicación Flask
app = Flask(__name__)

# ----------------------------
# Ruta principal de la web
@app.route("/")
def index():
    """
    Función que maneja la ruta principal '/'.
    Lee el CSV de resumen de usuarios, prepara los datos
    y los pasa a la plantilla HTML para visualización.
    """
    # Leer CSV de resumen de usuarios
    df = pd.read_csv("resumen_usuarios.csv")

    # Convertir los datos a diccionario (solo hay un registro)
    summary = df.to_dict(orient="records")[0]

    # Preparar datos de género
    gender_chart = {
        "Hombres": summary.get("total_hombres", 0),
        "Mujeres": summary.get("total_mujeres", 0)
    }

    # Preparar top 3 nacionalidades
    top_nats = [
        {"nat": summary.get("top1_nat", ""), "count": summary.get("top1_count", 0)},
        {"nat": summary.get("top2_nat", ""), "count": summary.get("top2_count", 0)},
        {"nat": summary.get("top3_nat", ""), "count": summary.get("top3_count", 0)},
    ]

    # Calcular “Otros” (usuarios no incluidos en el top 3)
    top_total = sum([n["count"] for n in top_nats])
    otros = summary["total_unicos"] - top_total
    top_nats.append({"nat": "Otros", "count": otros})

    # Renderizar la plantilla con todos los datos
    return render_template(
        "index.html",
        summary=summary,
        gender_chart=gender_chart,
        top_nats=top_nats
    )


# ----------------------------
# Ejecutar la app en modo desarrollo si se ejecuta directamente
if __name__ == "__main__":
    app.run(debug=True)
