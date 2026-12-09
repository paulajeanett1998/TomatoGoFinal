
import os
import importlib.util
from io import BytesIO

import numpy as np
import tensorflow as tf
from PIL import Image
from flask import Flask, request, jsonify

from AgenteTomatoGo import AgenteTomatoGo

app = Flask(__name__)

CARPETA = os.path.dirname(os.path.abspath(__file__))


def cargar_modulo(nombre, archivo):
    ruta = os.path.join(CARPETA, archivo)
    especificacion = importlib.util.spec_from_file_location(
        nombre, ruta
    )
    modulo = importlib.util.module_from_spec(especificacion)
    especificacion.loader.exec_module(modulo)
    return modulo


def cargar_agente():
    mod_intenciones = cargar_modulo(
        "Intenciones", "Intenciones.py"
    )
    mod_procesador = cargar_modulo(
        "ProcesadorTexto", "ProcesadorTexto.py"
    )
    mod_identificador = cargar_modulo(
        "IdentificadorIntenciones",
        "IdentificarIntenciones.py"
    )

    procesador = mod_procesador.ProcesadorTexto()
    identificador = mod_identificador.IdentificarIntenciones(
        mod_intenciones.intenciones, procesador
    )

    modelo = tf.keras.models.load_model(
        os.path.join(CARPETA, "modelo_tomatogo.keras")
    )

    return AgenteTomatoGo(
        identificador,
        modelo,
        ["álbumes", "peluches", "photocards"]
    )


agente = cargar_agente()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "estado": "activo",
        "aplicacion": "TomatoGo API"
    })


@app.route("/chat", methods=["POST"])
def chat():
    datos = request.get_json(silent=True) or {}
    mensaje = datos.get("mensaje", "")

    if not isinstance(mensaje, str) or not mensaje.strip():
        return jsonify({
            "error": "Debes enviar un mensaje de texto."
        }), 400

    resultado = agente.procesar_consulta(mensaje)
    return jsonify(resultado)


@app.route("/classify", methods=["POST"])
def classify():
    if "imagen" not in request.files:
        return jsonify({
            "error": "Debes adjuntar una imagen con el campo 'imagen'."
        }), 400

    try:
        imagen = Image.open(
            BytesIO(request.files["imagen"].read())
        ).convert("RGB")

        resultado = agente.clasificar_imagen(imagen)

        return jsonify(resultado)

    except Exception:
        return jsonify({
            "error": "No se pudo procesar la imagen. "
                     "Comprueba que sea un archivo de imagen válido."
        }), 400


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto, debug=False)
