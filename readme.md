import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# 1. Cargar variables de entorno
load_dotenv()

# --- INFRAESTRUCTURA COMPATIBLE ---
class HuggingFaceModel:
    def __init__(self, model_name):
        # Usamos el cliente oficial que es más estable
        self.client = InferenceClient(model=model_name, token=os.getenv("HF_TOKEN"))

    def generate_content(self, prompt, generation_config=None):
        temp = generation_config.get('temperature', 0.7) if generation_config else 0.7
        
        # CAMBIO CLAVE: Usamos chat_completion para que acepte modelos "Instruct"
        response = self.client.chat_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=temp,
        )
        
        # Extraemos el texto de la respuesta del chat
        texto_final = response.choices[0].message.content
        
        class Response:
            def __init__(self, text):
                self.text = text
        return Response(texto_final)

# --- TU CÓDIGO DE LA ACTIVIDAD ---

# Initialize the model (Este modelo es excelente y gratuito)
model = HuggingFaceModel('Qwen/Qwen2.5-7B-Instruct')

# Make your first API call
response = model.generate_content(
    "Hello! What can you do?",
    generation_config={
        "temperature": 0.7,
    }
)

# Print the response
print("-" * 20)
print(response.text)
print("-" * 20)
