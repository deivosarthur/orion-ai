import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config.config import EMBEDDING_MODEL

load_dotenv()


def obtener_embeddings():
    """
    Retorna el modelo de embeddings de Google.
    """

    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )