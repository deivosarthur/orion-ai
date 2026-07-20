from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos
from src.embeddings.embedding_generator import obtener_embeddings
from src.rag.vector_store import crear_vectorstore
from src.retriever.retriever import obtener_retriever
from src.chains.rag_chain import crear_rag_chain

documentos = cargar_documentos("data/documentos")

chunks = dividir_documentos(documentos)

embeddings = obtener_embeddings()

vectorstore = crear_vectorstore(chunks, embeddings)

retriever = obtener_retriever(vectorstore)

rag = crear_rag_chain(retriever)

pregunta = "¿Cuántos días de vacaciones corresponden?"

print(f"\nPregunta: {pregunta}\n")

respuesta = rag(pregunta)

print("Respuesta:\n")
print(respuesta)