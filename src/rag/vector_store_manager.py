from pathlib import Path

from src.loaders.pdf_loader import cargar_documentos
from src.text_splitters.text_splitter import dividir_documentos
from src.embeddings.embedding_generator import obtener_embeddings

from src.rag.vector_store import (
    crear_vectorstore,
    guardar_vectorstore,
    cargar_vectorstore,
)


def obtener_vectorstore(
    carpeta_pdf,
    ruta_indice,
):
    """
    Obtiene un Vector Store listo para usar.

    Si el índice ya existe, lo carga.

    Si no existe, lo crea y luego lo guarda.
    """

    embeddings = obtener_embeddings()

    ruta_indice = Path(ruta_indice)

    if ruta_indice.exists():

        print("Índice encontrado.")

        return cargar_vectorstore(
            ruta_indice,
            embeddings,
        )

    print("Índice no encontrado.")

    print("Creando nuevo índice...")

    documentos = cargar_documentos(carpeta_pdf)

    chunks = dividir_documentos(documentos)

    vectorstore = crear_vectorstore(
        chunks,
        embeddings,
    )

    guardar_vectorstore(
        vectorstore,
        ruta_indice,
    )

    print("Índice creado correctamente.")

    return vectorstore