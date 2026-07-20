from src.rag.vector_store_manager import obtener_vectorstore

print("Obteniendo Vector Store...\n")

vectorstore = obtener_vectorstore(
    carpeta_pdf="data/documentos",
    ruta_indice="data/faiss_index",
)

print("\nVector Store listo para utilizar.")

print(f"Cantidad de documentos indexados: {vectorstore.index.ntotal}")