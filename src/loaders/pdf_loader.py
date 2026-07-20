from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


def cargar_documentos(carpeta: str):
    """
    Carga todos los archivos PDF de una carpeta.

    Args:
        carpeta (str): Ruta donde se encuentran los PDFs.

    Returns:
        list: Lista de documentos de LangChain.
    """

    documentos = []

    carpeta_pdf = Path(carpeta)

    archivos = sorted(carpeta_pdf.glob("*.pdf"))

    if not archivos:
        raise FileNotFoundError(
            f"No se encontraron archivos PDF en: {carpeta}"
        )

    for archivo in archivos:
        print(f"Cargando: {archivo.name}")

        loader = PyPDFLoader(str(archivo))

        documentos.extend(loader.load())

    return documentos