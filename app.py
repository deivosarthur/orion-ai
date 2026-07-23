from pathlib import Path
import time
import streamlit as st
from datetime import datetime
from src.assistant.rag_assistant import RAGAssistant
from config.app_settings import *
# ==========================================================
# CONFIGURACIÓN GENERAL
# ==========================================================

BASE_DIR = Path(__file__).parent

CSS_FILE = BASE_DIR / "assets" / "style.css"
BANNER_FILE = BASE_DIR / "assets" / "banner.png"

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🤖",
    layout="wide",
)

# ==========================================================
# RECURSOS
# ==========================================================

@st.cache_resource
def obtener_assistant():
    return RAGAssistant()


def cargar_css():

    if CSS_FILE.exists():
        with open(CSS_FILE, encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True,
            )


# ==========================================================
# SIDEBAR
# ==========================================================

def mostrar_sidebar():

    with st.sidebar:

        
        st.title(APP_NAME)
        st.caption(APP_SUBTITLE)

        st.divider()

        st.success(SYSTEM_STATUS)

        st.info(DOCUMENT_NAME)

        st.metric(
            label="Modelo",
            value=MODEL_DISPLAY_NAME,
        )

        st.info(RAG_ENGINE_NAME)

        st.divider()

        st.subheader("Preguntas sugeridas")

        st.write("• Vacaciones")
        st.write("• Licencias")
        st.write("• Jornada laboral")
        st.write("• Beneficios")

        st.divider()
        
        if st.session_state.messages:

            historial = generar_historial()

            nombre = (
                f"orion_chat_"
                f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            )

            st.download_button(
                "Descargar conversación",
                data=historial,
                file_name=nombre,
                mime="text/markdown",
                use_container_width=True,
            )

            st.divider()

        if st.button(
            "Nueva conversación...",
            use_container_width=True,
        ):
            st.session_state.messages = []
            st.rerun()


# ==========================================================
# HERO
# ==========================================================

def mostrar_hero():

    if BANNER_FILE.exists():
        st.image(
            BANNER_FILE,
            use_container_width=True,
        )

    st.markdown(f"## --- {APP_NAME} ---")

    st.caption("Corporate Knowledge Assistant")

    st.info(APP_DESCRIPTION)


# ==========================================================
# BIENVENIDA
# ==========================================================

def mostrar_bienvenida():

    if st.session_state.messages:
        return

    st.subheader(WELCOME_TITLE)

    st.write(
        WELCOME_TEXT
    )

    col1, col2 = st.columns(2)

    

    for i, texto in enumerate(SUGGESTED_QUESTIONS):

        with (col1 if i % 2 == 0 else col2):

            with st.container(border=True):

                st.markdown(texto)

# ==========================================================
# CHAT
# ==========================================================

def mostrar_chat():

    for mensaje in st.session_state.messages:

        with st.chat_message(mensaje["role"]):

            st.markdown(
                mensaje["content"]
            )

def generar_historial():

    if not st.session_state.messages:
        return ""

    contenido = []

    contenido.append(f"# {APP_NAME}")
    contenido.append("")
    contenido.append(f"Fecha: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
    contenido.append("")

    for mensaje in st.session_state.messages:

        if mensaje["role"] == "user":
            contenido.append("## 👤 Usuario")
        else:
            contenido.append("## 🤖 ORION AI")

        contenido.append("")
        contenido.append(mensaje["content"])
        contenido.append("")
        contenido.append("---")
        contenido.append("")

    return "\n".join(contenido)
# ==========================================================
# INPUT
# ==========================================================

def procesar_pregunta(assistant):

    pregunta = st.chat_input(CHAT_PLACEHOLDER)

    if not pregunta:
        return

    with st.chat_message("user"):

        st.markdown(pregunta)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": pregunta,
        }
    )

    inicio = time.perf_counter()

    with st.spinner(SPINNER_TEXT):

        resultado = assistant.preguntar(
        pregunta
    )
    
    respuesta = resultado["respuesta"]
    documentos = resultado["documentos"]
    error = resultado.get("error")
    
    fin = time.perf_counter()

    tiempo = fin - inicio

    with st.chat_message("assistant"):

        st.markdown(respuesta)
        
        if error:

            with st.expander("Información técnica"):

                st.code(error)

        st.caption(f"Tiempo de respuesta: {tiempo:.2f} segundos")

        if documentos:

            with st.expander("Fuentes consultadas"):

                archivos = set()

                for doc in documentos:

                    fuente = doc.metadata.get("source", "Desconocido")

                    nombre = fuente.split("\\")[-1].split("/")[-1]

                    pagina = doc.metadata.get("page")

                    texto = f"• {nombre}"

                    if pagina is not None:
                        texto += f" (Página {pagina + 1})"

                    if texto not in archivos:
                        archivos.add(texto)
                        st.write(texto)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": respuesta,
        }
    )


# ==========================================================
# MAIN
# ==========================================================

def main():

    cargar_css()

    try:

        assistant = obtener_assistant()

    except Exception as e:

        st.error("❌ No fue posible iniciar ORION AI.")

        st.exception(e)

        st.stop()

    if "messages" not in st.session_state:

        st.session_state.messages = []

    mostrar_sidebar()

    mostrar_hero()

    mostrar_bienvenida()

    mostrar_chat()

    procesar_pregunta(
        assistant
    )


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()