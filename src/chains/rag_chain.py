import os

from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

modelo = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL"),
    temperature=0
)

prompt = ChatPromptTemplate.from_template(
    """
Eres un asistente de Recursos Humanos de NovaTech Solutions.

Responde únicamente utilizando la información entregada en el contexto.

Si la respuesta no está en el contexto responde:

"No encontré esa información en la documentación disponible."

Contexto:
{context}

Pregunta:
{question}
"""
)


def crear_rag_chain(retriever):

    def responder(pregunta):

        documentos = retriever.invoke(pregunta)

        contexto = "\n\n".join(
            doc.page_content for doc in documentos
        )

        chain = (
            prompt
            | modelo
            | StrOutputParser()
        )

        return chain.invoke(
            {
                "context": contexto,
                "question": pregunta
            }
        )

    return responder