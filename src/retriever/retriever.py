

from config.config import TOP_K


def obtener_retriever(vectorstore):
    """
    Convierte el Vector Store en un Retriever.
    """

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": TOP_K}
    )

    return retriever