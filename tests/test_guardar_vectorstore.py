from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos
from src.embeddings.embedding_generator import obtener_embeddings
from src.rag.vector_store import (
    crear_vectorstore,
    guardar_vectorstore
)

print("Cargando documentos...")
documentos = cargar_documentos("data/documentos")

print("Dividiendo documentos...")
chunks = dividir_documentos(documentos)

print("Generando embeddings...")
embeddings = obtener_embeddings()

print("Creando FAISS...")
vectorstore = crear_vectorstore(chunks, embeddings)

print("Guardando índice...")
guardar_vectorstore(
    vectorstore,
    "data/faiss_index"
)

print("¡Índice guardado correctamente!")