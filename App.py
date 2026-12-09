
import streamlit as st
import tensorflow as tf
from PIL import Image
import importlib.util
import os
import requests

from AgenteTomatoGo import AgenteTomatoGo


st.set_page_config(
    page_title="TomatoGo",
    page_icon="🍅"
)

st.title("🍅 TomatoGo")
st.write("Asistente virtual para productos por encargo")


@st.cache_resource
def cargar_componentes():
    carpeta = "."

    def cargar_modulo(nombre, archivo):
        ruta = f"{carpeta}/{archivo}"
        especificacion = importlib.util.spec_from_file_location(
            nombre, ruta
        )

        if especificacion is None or especificacion.loader is None:
            raise ImportError(f"No se pudo cargar {archivo}")

        modulo = importlib.util.module_from_spec(especificacion)
        especificacion.loader.exec_module(modulo)
        return modulo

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
        mod_intenciones.intenciones,
        procesador
    )

    modelo = tf.keras.models.load_model(
        "modelo_tomatogo.keras"
    )

    agente = AgenteTomatoGo(
        identificador,
        modelo,
        ["álbumes", "peluches", "photocards"]
    )

    return agente


try:
    agente = cargar_componentes()

    st.header("Pregunta a Tomatobot")

    pregunta = st.text_input(
        "Escribe tu pregunta sobre pedidos, pagos o envíos"
    )

    if st.button("Consultar"):
        if pregunta.strip():
            resultado = agente.procesar_consulta(pregunta)
            st.write(resultado["respuesta"])
        else:
            st.warning("Escribe una pregunta primero.")

    st.header("Clasificador de productos")

    archivo = st.file_uploader(
        "Sube una imagen de un producto",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if archivo is not None:
        imagen = Image.open(archivo).convert("RGB")

        st.image(
            imagen,
            caption="Imagen seleccionada",
            use_container_width=True
        )

        if st.button("Clasificar imagen"):
            resultado = agente.clasificar_imagen(imagen)

            st.success(
                f"Categoría: {resultado['categoria']}"
            )

            st.write(
                f"Confianza del modelo: "
                f"{resultado['confianza']:.1%}"
            )

except Exception as error:
    st.error(
        "No se pudieron cargar los componentes. "
        f"Verifica los archivos del proyecto. Detalle: {error}"
    )






























