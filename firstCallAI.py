# ------------------------------------------------------------------------ #
#                          Importació de llibreries                        #
# ------------------------------------------------------------------------ #

import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# ------------------------------------------------------------------------ #
#                        Configuració del model LLM                        #
# ------------------------------------------------------------------------ #

# Carreguem el fitxer .env amb la nostra API Key de Hugging Face
load_dotenv()

# Definim el model de funcionament de l'agent que es comunicarà amb la IA
class HuggingFaceModel:
    def __init__(self, model_name):
        # Inicialitzem el client amb el token des de les variables d'entorn
        self.client = InferenceClient(model=model_name, token=os.getenv("HF_TOKEN"))

    def generate_content(self, prompt, generation_config=None):
        # Establim la temperatura (per defecte 0.7 si no es proporciona cap config)
        temp = generation_config.get('temperature', 0.7) if generation_config else 0.7
        
        # Realitzem la crida al model mitjançant l'API de xat
        response = self.client.chat_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=temp,
        )
        
        # Extraiem el contingut de la resposta generada
        text_final = response.choices[0].message.content
        
        # Creem una classe interna per simular l'estructura de resposta de Gemini (.text)
        class Response:
            def __init__(self, text):
                self.text = text
        return Response(text_final)
    
# Definim el model gratuït de Hugging Face amb el qual ens comunicarem
model = HuggingFaceModel('Qwen/Qwen2.5-7B-Instruct')

# ------------------------------------------------------------------------ #
#                            Crida a l'API (Request)                       #
# ------------------------------------------------------------------------ #

# Enviem la petició amb la pregunta i una configuració de creativitat equilibrada
response = model.generate_content(
    "Hello! What can you do?",
    generation_config={
        "temperature": 0.7,
    }
)

# Mostrem la resposta per consola
print("-" * 20)
print(response.text)
print("-" * 20)