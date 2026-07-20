from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos
from src.embeddings.embedding_generator import obtener_embeddings
from src.rag.vector_store import crear_vectorstore

print("1. Cargando documentos...")
documentos = cargar_documentos("data/documentos")

print("2. Dividiendo documentos...")
chunks = dividir_documentos(documentos)

print("3. Generando modelo de embeddings...")
embeddings = obtener_embeddings()

print("4. Creando índice FAISS...")
vectorstore = crear_vectorstore(chunks, embeddings)

print("\n¡Vector Store creado correctamente!")

print(f"\nChunks indexados: {vectorstore.index.ntotal}")