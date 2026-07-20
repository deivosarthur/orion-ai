from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos
from src.embeddings.embedding_generator import obtener_embeddings
from src.rag.vector_store import crear_vectorstore
from src.retriever.retriever import obtener_retriever

print("1. Cargando documentos...")
documentos = cargar_documentos("data/documentos")

print("2. Dividiendo documentos...")
chunks = dividir_documentos(documentos)

print("3. Modelo de embeddings...")
embeddings = obtener_embeddings()

print("4. Creando FAISS...")
vectorstore = crear_vectorstore(chunks, embeddings)

print("5. Creando Retriever...")
retriever = obtener_retriever(vectorstore)

print("\nBuscando información...\n")

resultados = retriever.invoke(
    "¿Cuántos días de vacaciones corresponden?"
)

print(f"Se encontraron {len(resultados)} documentos.\n")

for i, doc in enumerate(resultados, start=1):
    print(f"----- Documento {i} -----")
    print(doc.page_content[:300])
    print()