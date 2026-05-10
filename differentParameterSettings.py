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
        self.client = InferenceClient(model=model_name, token=os.getenv("HF_TOKEN"))

    def generate_content(self, prompt, generation_config=None):
        config = generation_config if generation_config else {}
        
        # Mapeig de paràmetres per a Hugging Face
        temp = config.get('temperature', 0.7)
        max_tokens = config.get('max_output_tokens', 500)
        top_p = config.get('top_p', 0.9)
        
        # Realitzem la petició al model
        response = self.client.chat_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temp,
            top_p=top_p
        )
        
        text_final = response.choices[0].message.content
        
        # Classe interna per mantenir compatibilitat amb .text
        class Response:
            def __init__(self, text):
                self.text = text
        return Response(text_final)

# Inicialització del model (Qwen 2.5)
model = HuggingFaceModel('Qwen/Qwen2.5-7B-Instruct')

# ------------------------------------------------------------------------ #
#                            Gestió del Menú                               #
# ------------------------------------------------------------------------ #

def mostrar_menu():
    print("\n" + "="*30)
    print("      MENÚ DE TASQUES IA")
    print("="*30)
    print("1. Creative Writing (Història)")
    print("2. Factual Q&A (Dades i Capital)")
    print("3. Code Generation (Python)")
    print("4. Sortir")
    return input("\nTria una tasca a realitzar (1-4): ")

# ------------------------------------------------------------------------ #
#                            Bucle Principal                               #
# ------------------------------------------------------------------------ #

while True:
    opcio = mostrar_menu()

    if opcio == "1":
        print("\nGenerant història...")
        res = model.generate_content(
            "Write a short story about a robot that discovers a flower in a desert.",
            generation_config={"temperature": 0.9, "max_output_tokens": 500, "top_p": 0.9}
        )
        print("-" * 20)
        print(res.text)

    elif opcio == "2":
        print("\nConsultant dades...")
        res = model.generate_content(
            "What is the capital of France and its population?",
            generation_config={"temperature": 0.1, "max_output_tokens": 50, "top_p": 0.1}
        )
        print("-" * 20)
        print(res.text)

    elif opcio == "3":
        print("\nGenerant codi...")
        res = model.generate_content(
            "Write a Python function to calculate the area of a circle.",
            generation_config={"temperature": 0.3, "max_output_tokens": 300}
        )
        print("-" * 20)
        print(res.text)

    elif opcio == "4":
        print("Adéu!")
        break
    
    else:
        print("Opció no vàlida, torna-ho a intentar.")