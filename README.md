# 🤖 ORION AI

::: {align="center"}
# Corporate Knowledge Assistant

### *Transformando documentos en conocimiento inteligente*

[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)]()
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)]()
[![LangChain](https://img.shields.io/badge/LangChain-RAG-green.svg)]()
[![Google
Gemini](https://img.shields.io/badge/Google-Gemini-orange.svg)]()
[![FAISS](https://img.shields.io/badge/VectorDB-FAISS-blueviolet.svg)]()
[![License:
MIT](https://img.shields.io/badge/License-MIT-success.svg)]()

**ORION AI** es un asistente corporativo basado en **Retrieval-Augmented
Generation (RAG)** que transforma documentos PDF en una base de
conocimiento inteligente utilizando **Google Gemini**, **LangChain**,
**FAISS** y **Streamlit**.
:::

------------------------------------------------------------------------

# 📸 Vista previa

> Agrega aquí una captura del proyecto.

``` markdown
![ORION AI](screenshots/home.png)
```

------------------------------------------------------------------------

# 🚀 Características

-   Chat inteligente con IA.
-   Respuestas fundamentadas en documentos.
-   Motor RAG con LangChain.
-   Índice vectorial mediante FAISS.
-   Integración con Google Gemini.
-   Interfaz desarrollada con Streamlit.
-   Exportación de conversaciones.
-   Tiempo de respuesta.
-   Arquitectura modular.
-   Configuración centralizada.
-   Fácil mantenimiento y escalabilidad.

------------------------------------------------------------------------

# 🏗 Arquitectura

``` text
                 Usuario
                    │
                    ▼
        Streamlit Web Interface
                    │
                    ▼
             ORION Assistant
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
      Retriever          Prompt Builder
          │                   │
          └─────────┬─────────┘
                    ▼
             Google Gemini
                    │
                    ▼
             Respuesta Final
```

## Flujo RAG

``` mermaid
flowchart TD
A[Usuario] --> B[Pregunta]
B --> C[Retriever FAISS]
C --> D[Chunks relevantes]
D --> E[Prompt]
E --> F[Google Gemini]
F --> G[Respuesta]
```

------------------------------------------------------------------------

# 🛠 Tecnologías

  Tecnología      Uso
  --------------- ----------------
  Python          Backend
  Streamlit       Interfaz
  LangChain       Orquestación
  Google Gemini   LLM
  FAISS           Base vectorial
  dotenv          Configuración
  Pydantic        Validación

------------------------------------------------------------------------

# 📂 Estructura del proyecto

``` text
orion-ai/
├── app.py
├── assets/
├── config/
├── data/
│   ├── documentos/
│   └── faiss_index/
├── screenshots/
├── src/
│   ├── assistant/
│   ├── chains/
│   ├── embeddings/
│   ├── loaders/
│   ├── prompts/
│   ├── rag/
│   ├── retriever/
│   ├── text_splitters/
│   └── utils/
├── tests/
├── tools/
├── requirements.txt
└── README.md
```

------------------------------------------------------------------------

# ⚙ Instalación

``` bash
git clone https://github.com/deivosarthur/orion-ai.git
cd orion-ai

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

## Variables de entorno

``` env
GOOGLE_API_KEY=TU_API_KEY_AQUI
```

## Ejecutar

``` bash
streamlit run app.py
```

------------------------------------------------------------------------

# 💡 Ejemplos

-   ¿Cuántos días de vacaciones corresponden?
-   ¿Qué beneficios contempla el reglamento?
-   ¿Cuál es la jornada laboral?
-   Resume el documento.

------------------------------------------------------------------------

# 📈 Estado del proyecto

  Módulo           Estado
  --------------- --------
  UI                 ✅
  RAG                ✅
  FAISS              ✅
  Gemini             ✅
  Historial          ✅
  Exportación        ✅
  Configuración      ✅
  Documentación      🚧

------------------------------------------------------------------------

# 🛣 Roadmap

## v1.0

-   [x] Chat IA
-   [x] RAG
-   [x] FAISS
-   [x] Google Gemini
-   [x] Exportar conversación

## Próximas versiones

-   [ ] Docker
-   [ ] API REST
-   [ ] Multiusuario
-   [ ] Dashboard
-   [ ] OCR
-   [ ] Re-ranking
-   [ ] Hybrid Search
-   [ ] Múltiples bases documentales

------------------------------------------------------------------------

# 📚 Lo que aprendí

Durante este proyecto se aplicaron conocimientos sobre:

-   Arquitecturas RAG.
-   Ingeniería de Prompts.
-   LangChain.
-   Google Gemini.
-   Bases vectoriales.
-   FAISS.
-   Streamlit.
-   Modularización.
-   Git y GitHub.
-   Documentación técnica.

------------------------------------------------------------------------

# 👨‍💻 Autor

**Adolfo Puentes Hormazabal**

GitHub: https://github.com/deivosarthur/orion-ai

------------------------------------------------------------------------

# 🙏 Agradecimientos

-   Oracle Next Education
-   Alura LATAM
-   Google Gemini
-   LangChain
-   Streamlit

------------------------------------------------------------------------

# 📄 Licencia

Distribuido bajo la licencia **MIT**.

------------------------------------------------------------------------

> ⭐ Si este proyecto te resulta interesante, considera darle una
> estrella al repositorio.
