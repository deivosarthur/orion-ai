from langchain_community.vectorstores import FAISS


def crear_vectorstore(chunks, embeddings):
    return FAISS.from_documents(chunks, embeddings)


def guardar_vectorstore(vectorstore, ruta):
    """
    Guarda el índice FAISS en disco.
    """
    vectorstore.save_local(ruta)


def cargar_vectorstore(ruta, embeddings):
    """
    Carga un índice FAISS previamente guardado.
    """
    return FAISS.load_local(
        ruta,
        embeddings,
        allow_dangerous_deserialization=True
    )