


from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.config import *


def dividir_documentos(documentos):
    """
    Divide los documentos en fragmentos más pequeños.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_documents(documentos)

    return chunks