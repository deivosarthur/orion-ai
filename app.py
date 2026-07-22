import streamlit as st

from src.assistant.rag_assistant import RAGAssistant

from pathlib import Path



def cargar_css():
    """
    Carga la hoja de estilos principal de ORION AI.
    """

    BASE_DIR = Path(__file__).parent

    CSS_FILE = BASE_DIR / "assets" / "style.css"

    if CSS_FILE.exists():
        with open(CSS_FILE, encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True,
            )

# ==========================================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================================
st.set_page_config(
    page_title="ORION AI",
    page_icon="🤖",
    layout="wide",
)

# ==========================================================
# CACHE DEL ASISTENTE
# ==========================================================
@st.cache_resource
def obtener_assistant():
    return RAGAssistant()


assistant = obtener_assistant()

cargar_css()
# ==========================================================
# SESIÓN
# ==========================================================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================================
# SIDEBAR
# ==========================================================
with st.sidebar:

    st.title("ORION AI")

    st.caption("Asistente Corporativo")

    st.divider()

    st.subheader("🟢 Estado")

    st.success("Sistema operativo")

    st.divider()

    st.subheader("Base documental")

    st.write("Reglamento Interno")

    st.divider()

    st.subheader("Modelo")

    st.write("Gemini")

    st.subheader("Motor RAG")

    st.write("FAISS")

    st.divider()

    st.subheader("💡 Preguntas sugeridas")

    st.markdown("""
- Vacaciones
- Jornada laboral
- Licencias
- Beneficios
""")

    st.divider()

    if st.button("Nueva conversación", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

# ==========================================================
# HEADER
# ==========================================================
st.title("ORION AI")

st.caption(
    "Asistente Corporativo basado en IA Generativa"
)

st.write(
    "Consulta el Reglamento Interno utilizando **Gemini + LangChain + FAISS**."
)

st.divider()

# ==========================================================
# BIENVENIDA
# ==========================================================
if len(st.session_state.messages) == 0:

    st.info(
        """
 **Bienvenido**

Puedes consultar cualquier información contenida en el Reglamento Interno.

Algunas preguntas que puedes realizar:

- ¿Cuántos días de vacaciones corresponden?
- ¿Qué tipos de licencias existen?
- ¿Cuál es la jornada laboral?
- ¿Qué beneficios contempla el reglamento?
"""
    )

# ==========================================================
# HISTORIAL DEL CHAT
# ==========================================================
for mensaje in st.session_state.messages:

    with st.chat_message(mensaje["role"]):

        st.markdown(mensaje["content"])

# ==========================================================
# ENTRADA DEL USUARIO
# ==========================================================
pregunta = st.chat_input(
    "Escribe tu pregunta..."
)

if pregunta:

    with st.chat_message("user"):
        st.markdown(pregunta)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": pregunta,
        }
    )

    with st.spinner("Buscando respuesta..."):

        respuesta = assistant.preguntar(pregunta)

    with st.chat_message("assistant"):

        st.markdown(respuesta)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": respuesta,
        }
    )