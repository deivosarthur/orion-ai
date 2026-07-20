from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos

documentos = cargar_documentos("data/documentos")

chunks = dividir_documentos(documentos)

print(f"Documentos originales: {len(documentos)}")

print(f"Chunks generados: {len(chunks)}")

print(chunks[0].page_content)