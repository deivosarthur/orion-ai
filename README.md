# 🤖 ORION AI

> **Corporate Knowledge Assistant powered by Google Gemini, LangChain
> and FAISS**

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.59-red)
![LangChain](https://img.shields.io/badge/LangChain-RAG-success)
![FAISS](https://img.shields.io/badge/VectorDB-FAISS-blueviolet)
![License](https://img.shields.io/badge/License-MIT-green)

------------------------------------------------------------------------

## 📖 Descripción

**ORION AI** es un asistente corporativo basado en Retrieval-Augmented
Generation (RAG) que permite consultar documentación empresarial
utilizando Google Gemini, LangChain y FAISS.

## ✨ Características

-   Chat con IA
-   RAG con LangChain
-   Google Gemini
-   FAISS
-   Streamlit
-   PDFs como base de conocimiento
-   Tiempo de respuesta
-   Exportación de conversaciones
-   Configuración centralizada

## 🏗️ Arquitectura

``` text
Usuario
  ↓
Streamlit
  ↓
RAG Assistant
  ↓
Retriever (FAISS)
  ↓
Google Gemini
  ↓
Respuesta
```

## 📂 Estructura

``` text
orion-ai/
├── app.py
├── assets/
├── config/
├── data/
├── src/
├── tests/
├── tools/
├── requirements.txt
└── README.md
```

## ⚙️ Instalación

``` bash
git clone https://github.com/deivosarthur/orion-ai.git
cd orion-ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 🔑 Variables de entorno

``` env
GOOGLE_API_KEY=TU_API_KEY_AQUI
```

## ▶️ Ejecutar

``` bash
streamlit run app.py
```

## 💬 Ejemplos

-   ¿Cuántos días de vacaciones corresponden?
-   ¿Qué licencias existen?
-   ¿Cuál es la jornada laboral?
-   ¿Qué beneficios contempla el reglamento?

## 🗺️ Roadmap

### v1.0

-   [x] Streamlit
-   [x] RAG
-   [x] Google Gemini
-   [x] FAISS
-   [x] Exportación de conversación

### Futuro

-   [ ] Dashboard
-   [ ] Multi-documento
-   [ ] Autenticación

## 👨‍💻 Autor

Adolfo Puentes Hormazabal

Repositorio: https://github.com/deivosarthur/orion-ai

## 📄 Licencia

MIT
