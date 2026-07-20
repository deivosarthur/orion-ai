from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

print("Modelos disponibles:\n")

for modelo in client.models.list():
    print(modelo.name)