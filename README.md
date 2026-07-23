# 🤖 ORION AI

> **Corporate Knowledge Assistant**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Database-orange)
![Oracle ONE](https://img.shields.io/badge/Oracle%20ONE-Challenge-red)

Proyecto desarrollado para el **Challenge de Oracle Next Education (ONE)** y **Alura Latam**.

---

# 📖 Descripción

ORION AI es un asistente corporativo basado en Inteligencia Artificial Generativa que permite consultar documentos empresariales mediante una arquitectura **Retrieval-Augmented Generation (RAG)**.

La aplicación procesa documentos PDF, genera embeddings, almacena la información en un índice vectorial con FAISS y utiliza Google Gemini para responder preguntas en lenguaje natural.

---

# ✨ Características

- 📄 Consulta documentos PDF mediante IA.
- 🧠 Respuestas utilizando Google Gemini.
- 🔎 Recuperación semántica mediante FAISS.
- 🔗 Orquestación con LangChain.
- 💬 Interfaz conversacional desarrollada con Streamlit.
- ⚡ Arquitectura modular y escalable.

---

# 🏗 Arquitectura

```text
Usuario
    │
    ▼
Streamlit
    │
    ▼
RAG Assistant
    │
    ▼
Retriever
    │
    ▼
FAISS Vector Store
    │
    ▼
Google Gemini
    │
    ▼
Respuesta
```

---

# 🛠 Tecnologías

- Python
- Streamlit
- Google Gemini
- LangChain
- FAISS
- PyPDF
- Git
- GitHub

---

# 📂 Estructura del proyecto

```text
ORION-AI
│
├── assets/
├── config/
├── data/
│   ├── documentos/
│   ├── faiss_index/
│   └── vectorstore/
│
├── screenshots/
├── src/
│   ├── assistant/
│   ├── chains/
│   ├── embeddings/
│   ├── loaders/
│   ├── prompts/
│   ├── rag/
│   ├── retriever/
│   └── text_splitters/
│
├── tests/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# 🚀 Instalación

Clonar el repositorio:

```bash
git clone https://github.com/deivosarthur/orion-ai.git
```

Entrar al proyecto:

```bash
cd orion-ai
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual:

Windows

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la aplicación:

```bash
streamlit run app.py
```

---

# 💬 Ejemplos de preguntas

- ¿Cuántos días de vacaciones corresponden?
- ¿Cuál es la jornada laboral?
- ¿Qué beneficios contempla el reglamento?
- ¿Qué tipos de licencias existen?
- ¿Cómo funciona el feriado legal?

---

# 📌 Roadmap

- ✅ Arquitectura RAG
- ✅ Integración con Google Gemini
- ✅ Índice vectorial con FAISS
- ✅ Interfaz inicial en Streamlit
- 🔄 Rediseño de la interfaz (en desarrollo)
- ⏳ Soporte para múltiples documentos
- ⏳ Historial persistente de conversaciones
- ⏳ Panel de administración

---

# 👨‍💻 Autor

**Adolfo Puentes Hormazabal**

Proyecto desarrollado para el **Challenge de Oracle Next Education (ONE)** y **Alura Latam**.

- GitHub: https://github.com/deivosarthur
- LinkedIn: https://www.linkedin.com/in/adolfopuentes/

---

# 📄 Licencia

Este proyecto fue desarrollado con fines educativos como parte del programa **Oracle Next Education (ONE)** y **Alura Latam**.
```
alura-agente-rrhh
├─ app.py
├─ assets
│  ├─ banner.png
│  ├─ favicon.png
│  ├─ logo.svg
│  └─ style.css
├─ config
│  ├─ app_settings.py
│  └─ config.py
├─ data
│  ├─ documentos
│  │  ├─ fuente
│  │  │  ├─ 00_empresa.md
│  │  │  ├─ 01_reglamento.md
│  │  │  ├─ 02_vacaciones.md
│  │  │  ├─ 03_beneficios.md
│  │  │  ├─ 04_teletrabajo.md
│  │  │  └─ 05_faq.md
│  │  └─ Reglamento_Prueba.pdf
│  └─ faiss_index
│     ├─ index.faiss
│     └─ index.pkl
├─ prueba.py
├─ README.md
├─ requirements.txt
├─ screenshots
├─ src
│  ├─ assistant
│  │  └─ rag_assistant.py
│  ├─ chains
│  │  └─ rag_chain.py
│  ├─ embeddings
│  │  └─ embedding_generator.py
│  ├─ loaders
│  │  └─ pdf_loader.py
│  ├─ prompts
│  ├─ rag
│  │  ├─ vector_store.py
│  │  └─ vector_store_manager.py
│  ├─ retriever
│  │  └─ retriever.py
│  ├─ text_splitters
│  │  └─ text_splitter.py
│  └─ utils
├─ tests
│  ├─ listar_modelos.py
│  ├─ test_embeddings.py
│  ├─ test_gemini.py
│  ├─ test_guardar_vectorstore.py
│  ├─ test_pdf_loader.py
│  ├─ test_rag_assistant.py
│  ├─ test_rag_chain.py
│  ├─ test_retriever.py
│  ├─ test_text_splitter.py
│  ├─ test_vectorstore.py
│  └─ test_vector_store_manager.py
├─ tools
│  └─ generar_pdf.py
└─ venv

```