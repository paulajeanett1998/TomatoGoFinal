class AgenteTomatoGo:
    def __init__(self, identificador, modelo_visual, clases):
        self.identificador = identificador
        self.modelo_visual = modelo_visual
        self.clases = clases
    
    def procesar_consulta(self, mensaje):
        resultado = self.identificador.identificar(mensaje)


        if resultado is not None:
            return {
                "tipo": "chatbot",
                "respuesta": resultado.respuesta
            }
 
        return {
            "tipo": "desconocido",
            "respuesta": (
                "No pude identificar tu pregunta. "
                "Puedes reformularla o te conectamos con atención al cliente."
            )
        }

    def clasificar_imagen(self, imagen):
        import numpy as np
        import tensorflow as tf
        
        imagen = imagen.resize((224, 224)).convert("RGB")
        arreglo = np.array(imagen, dtype=np.float32)
        arreglo = np.expand_dims(arreglo, axis=0)   

        predicciones = self.modelo_visual.predict(
            arreglo, verbose = 0
        )[0]

        indice = int(np.argmax(predicciones))
        
        return {
            "categoria": self.clases[indice],
            "confianza": float(predicciones[indice])
        }
          