

import os
import requests
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="TomatoGo",
    page_icon="🍅"
)

st.title("🍅 TomatoGo")
st.write("Asistente virtual para productos por encargo")

API_URL = st.secrets.get(
    "TOMATOGO_API_URL",
    os.getenv("TOMATOGO_API_URL", "")
).rstrip("/")


st.header("Pregunta a Tomatobot")

pregunta = st.text_input(
    "Escribe tu pregunta sobre pedidos, pagos o envíos"
)

if st.button("Consultar"):
    if not pregunta.strip():
        st.warning("Escribe una pregunta primero.")
    elif not API_URL:
        st.error(
            "La API de TomatoGo no está configurada. "
            "Configura TOMATOGO_API_URL en Streamlit Cloud."
        )
    else:
        try:
            respuesta = requests.post(
                f"{API_URL}/chat",
                json={"mensaje": pregunta},
                timeout=30
            )
            respuesta.raise_for_status()
            resultado = respuesta.json()
            st.write(resultado["respuesta"])
        except requests.RequestException as error:
            st.error(
                "No se pudo conectar con la API de TomatoGo. "
                "Verifica que Flask y Cloudflare sigan activos."
            )


st.header("Clasificador de productos")

archivo = st.file_uploader(
    "Sube una imagen de un producto",
    type=["jpg", "jpeg", "png", "webp"]
)

if archivo is not None:
    try:
        imagen = Image.open(archivo).convert("RGB")

        st.image(
            imagen,
            caption="Imagen seleccionada",
            use_container_width=True
        )

        if st.button("Clasificar imagen"):
            if not API_URL:
                st.error(
                    "La API de TomatoGo no está configurada."
                )
            else:
                archivo.seek(0)

                respuesta = requests.post(
                    f"{API_URL}/classify",
                    files={
                        "imagen": (
                            archivo.name,
                            archivo.getvalue(),
                            archivo.type or "application/octet-stream"
                        )
                    },
                    timeout=60
                )

                respuesta.raise_for_status()
                resultado = respuesta.json()

                st.success(
                    f"Categoría: {resultado['categoria']}"
                )
                st.write(
                    "Confianza del modelo: "
                    f"{resultado['confianza']:.1%}"
                )

    except requests.RequestException:
        st.error(
            "No se pudo conectar con la API de TomatoGo. "
            "Comprueba que el servidor siga activo."
        )
    except Exception as error:
        st.error(
            f"No se pudo procesar la imagen: {error}"
        )
