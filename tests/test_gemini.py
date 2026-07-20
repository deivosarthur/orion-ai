import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

modelo = os.getenv("GEMINI_MODEL")

respuesta = client.models.generate_content(
    model=modelo,
    contents="Responde solamente: Hola Adolfo"
)

print(respuesta.text)