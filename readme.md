### Estructura de l'activitat

En aquesta activitat pràctica ens demanaven que, mitjançant Hugging Face i un codi de Python del tutorial del Moodle de LangChain, el modifiquéssim per a fer una API call a un model d'IA gratuït de Hugging Face. A més a més, haurem de fer  tres comprovacions diferents on la IA ens farà una història creativa, una recerca de dades/capitals i l'última serà que ens generi un codi de Python qualsevol.

```
/projecte-llm-IA
├── README.md
├── .env
├── requirements.txt
├── differentParameterSettings.py
├── firstCallAI.py

```

### Creació del entorn i dependecies

Primerament, per a poder realitzar les comprovacions de la meva activitat, hauràs de crear-te una nova carpeta on hauràs de crear un nou entorn virtual de Python per a no haver d'instal·lar les llibreries i tot a la nostra màquina real, i ficar dins de la carpeta el requirements.txt per a instal·lar les dependències. Llavors haurem de ficar aquestes comandes on creem un nou entorn virtual, l'activem i instal·lem les dependències de les llibreries que ens faran falta per al nostre codi.

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Obtenció de ls api key

Per a obtenir l'API key que farem servir durant l'activitat amb una variable d'entorn en la nostra carpeta de l'activitat, haurem de registrar-nos a Hugging Face i, en el nostre perfil, anar a access tokens on crearem una nova API key de tipus read. Una vegada tinguem la nostra API key de Hugging Face, la haurem de copiar al fitxer .env.

<img width="880" height="87" alt="image" src="https://github.com/user-attachments/assets/ffa18b48-f414-4f28-9015-f278d14b4419" />

### Comprovacions dels codis

Una vegada creada i afegida a l'arxiu de variables d'entorn la nostra API key de Hugging Face, només haurem d'executar els dos codis. En el primer, firstCallAI.py, ens mostrarà una resposta de la IA on ens diu el que ella fa. En el segon, he fet un menú per a elegir entre els tres tipus de respostes que demanava l'activitat per a que sigui més còmode fer les comprovacions. El funcionament és bàsicament un menú on tens quatre opcions: la primera és la de la història, la segona és la de la recerca d'informació, la tercera la de generar un codi de Python qualsevol i l'última per a sortir del programa.

<img width="584" height="296" alt="Captura desde 2026-05-10 16-53-10" src="https://github.com/user-attachments/assets/7ba76ae1-15fb-4225-bbf7-02567744b619" /> &nbsp; &nbsp;

<img width="776" height="788" alt="Captura desde 2026-05-10 17-06-51" src="https://github.com/user-attachments/assets/60ee5f24-23e7-4274-b783-1d766d77a5fb" /> &nbsp; &nbsp;

<img width="772" height="781" alt="Captura desde 2026-05-10 17-07-09" src="https://github.com/user-attachments/assets/f44af748-ae96-466b-a354-90442a5deca4" /> &nbsp; &nbsp;

<img width="772" height="781" alt="Captura desde 2026-05-10 17-07-38" src="https://github.com/user-attachments/assets/1de4b789-f178-4cd7-8b24-004050d5fe68" /> &nbsp; &nbsp;



