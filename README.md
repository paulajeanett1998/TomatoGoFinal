Nombre del proyecto: 
Proyecto Final "Framework modular de machine learning para análisis predictivo empresarial"

Descripción breve: 
TomatoGo es una aplicación web diseñada para realizar consultas de pedidos, pagos y envíos de productos por encargo. Contiene un chatbot, un clasificador visual de productos y una API REST para comunicar los servicios de inferencia con la interfaz web.

Tecnologías utilizadas:
•	Python: lenguaje principal de programación.
•	Streamlit: desarrollo de la interfaz web.
•	Flask: implementación de la API REST.
•	TensorFlow y Keras: desarrollo y ejecución del clasificador visual.
•	MobileNetV2: arquitectura preentrenada utilizada como base del modelo visual.
•	Pillow (PIL): procesamiento de imágenes.
•	NumPy: operaciones con datos numéricos.
•	NLTK: herramientas de procesamiento de texto.
•	Requests: comunicación HTTP entre Streamlit y Flask.

Estructura del proyecto:
Los archivos principales del proyecto son los siguientes.
•	App.py: interfaz web de Streamlit.
•	api.py: API REST desarrollada con Flask.
•	AgenteTomatoGo.py: lógica del agente inteligente.
•	Intenciones.py: definición de intenciones y respuestas.
•	IdentificarIntenciones.py: identificación de consultas.
•	ProcesadorTexto.py: normalización y procesamiento del texto.
•	modelo_tomatogo.keras: modelo entrenado para clasificación visual.
•	requirements.txt: dependencias necesarias para ejecutar el proyecto.
•	TomatoBot.ipynb: notebook de desarrollo y experimentación.

Instalación y ejecución:
Requisitos previos
Se requiere Python, acceso a los archivos del proyecto y las dependencias indicadas en requirements.txt.
Instalación de dependencias
pip install -r requirements.txt

Ejecución de la API:
python api.py
Por defecto, la API utiliza el puerto 5000, salvo que se configure otro mediante la variable de entorno PORT.

Ejecución de la interfaz;
En otra terminal, configura TOMATOGO_API_URL con la dirección accesible de la API y ejecuta:
streamlit run App.py

En el despliegue publicado, la dirección de la API se configura mediante los Secrets de Streamlit Community Cloud.
Nota: Cloudflare Quick Tunnel proporciona una dirección temporal. La API debe permanecer activa y accesible para que la interfaz pueda utilizar sus servicios.


Nota sobre el uso responsable de IA:
No se manejaron datos personales ni información que pueda perjudicar a la empresa o clientes. Se utilizaron fuentes confiables para la elaboración de este proyecto y la utilización de la IA para la investigación solo se utilizó como apoyo en creación de datos.
