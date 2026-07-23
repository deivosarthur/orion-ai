from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DOCUMENTOS_DIR = DATA_DIR / "documentos"

FAISS_INDEX_DIR = DATA_DIR / "faiss_index"

MODEL_NAME = "gemini-3.5-flash"

EMBEDDING_MODEL = "models/gemini-embedding-001"

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

TOP_K = 3

APP_VERSION = "1.0.0"

DEBUG = True