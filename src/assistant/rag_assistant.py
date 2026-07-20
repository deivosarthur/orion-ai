from config.config import DOCUMENTOS_DIR, FAISS_INDEX_DIR
from src.rag.vector_store_manager import obtener_vectorstore
from src.retriever.retriever import obtener_retriever
from src.chains.rag_chain import crear_rag_chain


class RAGAssistant:

    def __init__(
        self,
        carpeta_pdf=DOCUMENTOS_DIR,
        ruta_indice=FAISS_INDEX_DIR,
    ):

        vectorstore = obtener_vectorstore(
            carpeta_pdf,
            ruta_indice,
        )

        retriever = obtener_retriever(
            vectorstore
        )

        self.rag = crear_rag_chain(
            retriever
        )

    def preguntar(
        self,
        pregunta,
    ):

        return self.rag(
            pregunta
        )