import streamlit as st

from src.assistant.rag_assistant import RAGAssistant

st.set_page_config(
    page_title="Asistente RRHH",
    page_icon="🤖",
    layout="wide",
)

# ==========================
# Cache del asistente
# ==========================
@st.cache_resource
def obtener_assistant():

    return RAGAssistant()

# ==========================
# Inicializar sesión
# ==========================
if "messages" not in st.session_state:
    st.session_state.messages = []

assistant = obtener_assistant()

# ==========================
# Sidebar
# ==========================
with st.sidebar:

    st.title("🤖 Asistente RRHH")

    st.markdown("### Tecnologías")

    st.markdown("""
- LangChain
- Gemini
- FAISS
- Streamlit
""")

    st.divider()

    st.markdown("### Ejemplos de preguntas")

    st.markdown("""
- ¿Cuántos días de vacaciones corresponden?
- ¿Cuál es la jornada laboral?
- ¿Qué permisos existen?
- ¿Cómo funcionan las licencias?
""")

    st.divider()

    if st.button("🗑️ Nueva conversación"):

        st.session_state.messages = []

        st.rerun()

# ==========================
# Página principal
# ==========================
st.title("🤖 Asistente de Recursos Humanos")

st.write(
    "Consulta el Reglamento Interno mediante Inteligencia Artificial."
)

# ==========================
# Mostrar historial
# ==========================
for mensaje in st.session_state.messages:

    with st.chat_message(mensaje["role"]):

        st.markdown(mensaje["content"])

# ==========================
# Entrada del usuario
# ==========================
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