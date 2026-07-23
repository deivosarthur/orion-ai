from config.config import DOCUMENTOS_DIR, FAISS_INDEX_DIR
from src.chains.rag_chain import crear_rag_chain
from src.rag.vector_store_manager import obtener_vectorstore
from src.retriever.retriever import obtener_retriever
import traceback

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

        try:

            return self.rag(
                pregunta
            )

        except Exception as e:

            return {
                "respuesta": (
                    "❌ Ocurrió un error al consultar el asistente.\n\n"
                    "Verifica la configuración del sistema o inténtalo nuevamente."
                ),
                "documentos": [],
                "error": str(e),
            }