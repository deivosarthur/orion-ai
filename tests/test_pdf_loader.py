

from src.loaders.pdf_loader import cargar_documentos


documentos = cargar_documentos("data/documentos")

print(f"\nTotal de documentos cargados: {len(documentos)}")

print("\nPrimer documento:\n")

print(documentos[0].page_content[:500])

print("\nMetadata:")

print(documentos[0].metadata)