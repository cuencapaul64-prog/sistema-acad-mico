import os
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "cambia-esta-clave-en-produccion")

MAX_FALTAS = 10

def clasificar_estudiante(notas, faltas):
    promedio = sum(notas) / len(notas)
    if faltas > MAX_FALTAS:
        estado = "Reprueba por faltas"
    elif promedio >= 7:
        estado = "Aprueba"
    elif promedio >= 5:
        estado = "Recuperación"
    else:
        estado = "Reprueba por notas"
    return round(promedio, 2), estado

@app.route("/", methods=["GET", "POST"])
def index():
    if "estudiantes" not in session:
        session["estudiantes"] = []

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        try:
            notas = [
                float(request.form.get("nota1", "")),
                float(request.form.get("nota2", "")),
                float(request.form.get("nota3", "")),
            ]
            faltas = int(request.form.get("faltas", ""))
        except (TypeError, ValueError):
            flash("Verifique que las notas y las faltas sean números válidos.", "error")
            return redirect(url_for("index"))

        if not nombre:
            flash("Ingrese el nombre del estudiante.", "error")
        elif any(nota < 0 or nota > 10 for nota in notas):
            flash("Cada nota debe estar entre 0 y 10.", "error")
        elif faltas < 0:
            flash("Las faltas no pueden ser negativas.", "error")
        else:
            promedio, estado = clasificar_estudiante(notas, faltas)
            estudiantes = session["estudiantes"]
            estudiantes.append({
                "nombre": nombre,
                "nota1": notas[0],
                "nota2": notas[1],
                "nota3": notas[2],
                "faltas": faltas,
                "promedio": promedio,
                "estado": estado,
            })
            session["estudiantes"] = estudiantes
            session.modified = True
            flash(f"Se registró a {nombre} correctamente.", "success")

        return redirect(url_for("index"))

    estudiantes = session.get("estudiantes", [])
    resumen = {
        "total": len(estudiantes),
        "aprobados": sum(e["estado"] == "Aprueba" for e in estudiantes),
        "reprobados": sum(e["estado"].startswith("Reprueba") for e in estudiantes),
        "recuperacion": sum(e["estado"] == "Recuperación" for e in estudiantes),
    }
    return render_template("index.html", estudiantes=estudiantes, resumen=resumen)

@app.route("/limpiar", methods=["POST"])
def limpiar():
    session["estudiantes"] = []
    flash("Se limpió la lista de estudiantes.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
