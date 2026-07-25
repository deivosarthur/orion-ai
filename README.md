<div align="center">

# 🤖 ORION AI

### Corporate Knowledge Assistant

> **Transformando documentos en conocimiento inteligente**

---

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-RAG-00A67E?style=for-the-badge)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Database-6A5ACD?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

---

🚀 **Demo:** *Próximamente*

📄 **Documentación:** En desarrollo

🟢 **Estado:** Proyecto activo

</div>
# 📖 Descripción

**ORION AI** es un asistente corporativo basado en **Retrieval-Augmented Generation (RAG)**, diseñado para transformar documentos en una base de conocimiento inteligente mediante el uso de **Google Gemini**, **LangChain** y **FAISS**.

El proyecto permite consultar documentación en lenguaje natural, recuperando información relevante desde documentos PDF para generar respuestas fundamentadas y contextualizadas.

Desarrollado como parte del programa **Oracle Next Education (ONE)** y **Alura Latam**, ORION AI aplica conceptos de Inteligencia Artificial Generativa, búsqueda semántica y arquitecturas RAG para construir una solución moderna, modular y escalable.

# ✨ Características

- 💬 **Chat conversacional con IA**  
  Interactúa con la documentación mediante preguntas en lenguaje natural.

- 📄 **Consulta inteligente de documentos**  
  Recupera información desde documentos PDF utilizando búsqueda semántica.

- 🧠 **Generación de respuestas con Google Gemini**  
  Produce respuestas contextualizadas basadas en la información recuperada.

- 🔎 **Motor RAG (Retrieval-Augmented Generation)**  
  Combina recuperación de información y modelos de lenguaje para mejorar la precisión de las respuestas.

- 📚 **Búsqueda semántica con FAISS**  
  Localiza los fragmentos más relevantes de la base de conocimiento mediante embeddings vectoriales.

- ⚡ **Interfaz web desarrollada con Streamlit**  
  Experiencia de usuario simple, rápida e intuitiva.

- 📖 **Visualización de fuentes consultadas**  
  Muestra los documentos utilizados para generar cada respuesta, aportando mayor transparencia.

- 📤 **Exportación de conversaciones**  
  Permite descargar el historial del chat en formato Markdown.

- ⏱️ **Tiempo de respuesta**  
  Informa el tiempo requerido para procesar cada consulta.

- 🏗️ **Arquitectura modular**  
  Proyecto organizado en componentes independientes para facilitar su mantenimiento y escalabilidad.

- ⚙️ **Configuración centralizada**  
  Parámetros y configuraciones gestionados desde un único punto para simplificar la administración.

# 📸 Capturas de pantalla

## 🏠 Pantalla principal

<p align="center">
  <img src="screenshots/home.png" alt="Pantalla principal de ORION AI" width="900">
</p>

La interfaz principal permite iniciar una conversación con el asistente, acceder a preguntas sugeridas y consultar la documentación de forma intuitiva.

---

## 💬 Conversación con el asistente

<p align="center">
  <img src="screenshots/chat.png" alt="Chat con ORION AI" width="900">
</p>

Las respuestas son generadas utilizando un motor RAG basado en Google Gemini, mostrando información contextualizada a partir de los documentos disponibles.

---

## 📚 Fuentes consultadas

<p align="center">
  <img src="screenshots/sources.png" alt="Fuentes consultadas" width="900">
</p>

Cada respuesta puede mostrar los documentos utilizados durante la recuperación de información, proporcionando mayor transparencia y trazabilidad.

---

## ⚙️ Panel lateral

<p align="center">
  <img src="screenshots/sidebar.png" alt="Panel lateral" width="350">
</p>

Desde el panel lateral es posible acceder a información del proyecto, descargar conversaciones y visualizar el estado general de la aplicación.

------------------------------------------------------------------------

# 🏗️ Arquitectura

ORION AI implementa una arquitectura basada en **Retrieval-Augmented Generation (RAG)**, donde la recuperación de información y la generación de respuestas trabajan de forma conjunta para ofrecer respuestas precisas y fundamentadas en documentos.

## Arquitectura general

```mermaid
flowchart TD

A[👤 Usuario]
A --> B[💻 Streamlit]

B --> C[RAG Assistant]

C --> D[Retriever]

D --> E[(FAISS)]

E --> F[Documentos relevantes]

F --> G[Prompt]

G --> H[Google Gemini]

H --> I[💬 Respuesta]

I --> B
```

---

## Flujo de una consulta

```mermaid
flowchart LR

A[Usuario realiza una pregunta]
-->
B[Consulta enviada al Assistant]

B
-->
C[Retriever busca documentos]

C
-->
D[FAISS obtiene los fragmentos más relevantes]

D
-->
E[Construcción del Prompt]

E
-->
F[Google Gemini]

F
-->
G[Respuesta basada en documentos]

G
-->
H[Visualización de fuentes]
```

---

## Componentes principales

| Componente | Responsabilidad |
|------------|-----------------|
| **Streamlit** | Interfaz web del usuario. |
| **RAG Assistant** | Coordina el flujo completo de la consulta. |
| **Retriever** | Recupera la información más relevante. |
| **FAISS** | Índice vectorial para búsqueda semántica. |
| **Google Gemini** | Genera respuestas utilizando el contexto recuperado. |
| **Base documental** | Conjunto de documentos PDF utilizados como fuente de conocimiento. |

---

## Principios de diseño

- 🧩 Arquitectura modular.
- 🔄 Separación de responsabilidades.
- 📈 Fácil mantenimiento y escalabilidad.
- ⚡ Recuperación eficiente mediante búsqueda semántica.
- 📚 Respuestas fundamentadas en la documentación disponible.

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
# 🛠️ Tecnologías utilizadas

ORION AI fue desarrollado utilizando tecnologías modernas enfocadas en Inteligencia Artificial Generativa, Recuperación de Información y desarrollo de aplicaciones web en Python.

| Tecnología | Descripción | Rol en el proyecto |
|------------|-------------|--------------------|
| **Python** | Lenguaje principal | Desarrollo de toda la aplicación. |
| **Streamlit** | Framework Web | Interfaz gráfica del asistente. |
| **Google Gemini** | Large Language Model (LLM) | Generación de respuestas inteligentes. |
| **LangChain** | Framework para aplicaciones LLM | Orquestación del flujo RAG. |
| **FAISS** | Base de datos vectorial | Búsqueda semántica de documentos. |
| **Google AI Studio** | Plataforma de IA | Administración de la API de Gemini. |
| **PyPDF** | Procesamiento de PDF | Lectura de documentos. |
| **python-dotenv** | Variables de entorno | Gestión segura de configuraciones. |
| **Markdown** | Documentación | Exportación de conversaciones y documentación del proyecto. |
| **Git & GitHub** | Control de versiones | Gestión y publicación del código fuente. |

---

## 📦 Dependencias principales

- Google Generative AI
- LangChain
- LangChain Google GenAI
- LangChain Community
- FAISS
- Streamlit
- PyPDF
- python-dotenv

---

## 💻 Entorno de desarrollo

- **Sistema Operativo:** Windows 11
- **Lenguaje:** Python 3.x
- **Editor:** Visual Studio Code
- **Control de versiones:** Git
- **Repositorio:** GitHub
------------------------------------------------------------------------

# 📂 Estructura del proyecto

ORION AI está organizado siguiendo una arquitectura modular, donde cada componente tiene una responsabilidad específica, facilitando el mantenimiento, la escalabilidad y la reutilización del código.

```text
orion-ai/
│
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

## Descripción de los directorios

| Directorio | Descripción |
|------------|-------------|
| **app.py** | Punto de entrada de la aplicación Streamlit. |
| **assets/** | Recursos gráficos como logos, iconos, estilos e imágenes. |
| **config/** | Configuración general de la aplicación y variables globales. |
| **data/documentos/** | Documentos PDF que conforman la base de conocimiento. |
| **data/faiss_index/** | Índice vectorial utilizado para la búsqueda semántica. |
| **screenshots/** | Capturas utilizadas en la documentación del proyecto. |
| **src/assistant/** | Lógica principal del asistente. |
| **src/chains/** | Construcción de cadenas de procesamiento con LangChain. |
| **src/embeddings/** | Generación y gestión de embeddings. |
| **src/loaders/** | Carga de documentos. |
| **src/prompts/** | Plantillas de prompts utilizadas por el modelo. |
| **src/rag/** | Implementación del flujo Retrieval-Augmented Generation (RAG). |
| **src/retriever/** | Recuperación de información desde FAISS. |
| **src/text_splitters/** | División de documentos en fragmentos (chunks). |
| **src/utils/** | Funciones auxiliares reutilizables. |
| **tests/** | Pruebas del proyecto. |
| **tools/** | Scripts y herramientas de apoyo para el desarrollo. |

---

## Principios de organización

La estructura del proyecto sigue una arquitectura modular basada en la separación de responsabilidades, permitiendo que cada componente pueda evolucionar de manera independiente y facilitando la incorporación de nuevas funcionalidades en futuras versiones.

------------------------------------------------------------------------
# ⚙️ Instalación y ejecución

## Requisitos

Antes de comenzar, asegúrate de tener instalado:

- Python 3.11 o superior
- Git
- Visual Studio Code (opcional)
- Una API Key de Google Gemini

---

## 1. Clonar el repositorio

```bash
git clone https://github.com/deivosarthur/orion-ai.git

cd orion-ai
```

---

## 2. Crear un entorno virtual

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Configurar las variables de entorno

Crear un archivo llamado **.env** en la raíz del proyecto.

```env
GOOGLE_API_KEY=TU_API_KEY_AQUI
```

---

## 5. Ejecutar la aplicación

```bash
streamlit run app.py
```

Una vez iniciada la aplicación, Streamlit mostrará una dirección similar a:

```text
http://localhost:8501
```

Abre esa URL en tu navegador para comenzar a utilizar ORION AI.

---

# 🧠 ¿Cómo funciona ORION AI?

ORION AI utiliza una arquitectura **Retrieval-Augmented Generation (RAG)** para responder preguntas utilizando información proveniente de documentos. En lugar de depender únicamente del conocimiento del modelo de lenguaje, recupera el contexto más relevante antes de generar cada respuesta.

## Flujo de funcionamiento

```mermaid
flowchart TD

A[👤 Usuario realiza una pregunta]
--> B[Interfaz Streamlit]

B --> C[RAG Assistant]

C --> D[Retriever]

D --> E[FAISS]

E --> F[Recuperación de documentos relevantes]

F --> G[Construcción del Prompt]

G --> H[Google Gemini]

H --> I[Respuesta fundamentada]

I --> J[Visualización de fuentes]

J --> K[Respuesta al usuario]
```

---

## Paso a paso

### 1. Recepción de la consulta

El usuario escribe una pregunta en la interfaz web desarrollada con Streamlit.

### 2. Búsqueda semántica

El **Retriever** consulta el índice vectorial de **FAISS** para localizar los fragmentos de documentos más relacionados con la pregunta.

### 3. Recuperación del contexto

Los documentos recuperados se utilizan como contexto para construir un prompt enriquecido.

### 4. Generación de la respuesta

El prompt es enviado a **Google Gemini**, que genera una respuesta basada tanto en la consulta del usuario como en la información recuperada.

### 5. Presentación del resultado

La respuesta es mostrada en la interfaz junto con las fuentes utilizadas, permitiendo al usuario conocer el origen de la información.

---

## Beneficios de esta arquitectura

- ✅ Respuestas basadas en documentos.
- ✅ Menor riesgo de alucinaciones.
- ✅ Recuperación semántica eficiente.
- ✅ Mayor transparencia al mostrar las fuentes utilizadas.
- ✅ Arquitectura escalable para incorporar nuevas bases documentales.

# 🗺️ Roadmap

El desarrollo de ORION AI está organizado en versiones incrementales, permitiendo incorporar nuevas funcionalidades sin afectar la estabilidad del proyecto.

## ✅ Versión 1.0 (Actual)

### Inteligencia Artificial
- [x] Integración con Google Gemini.
- [x] Arquitectura Retrieval-Augmented Generation (RAG).
- [x] Recuperación semántica mediante FAISS.

### Gestión documental
- [x] Consulta de documentos PDF.
- [x] Recuperación de contexto para las respuestas.
- [x] Visualización de las fuentes consultadas.

### Interfaz
- [x] Aplicación web desarrollada con Streamlit.
- [x] Chat conversacional.
- [x] Preguntas sugeridas.
- [x] Tiempo de respuesta.
- [x] Exportación de conversaciones en formato Markdown.

### Arquitectura
- [x] Proyecto modular.
- [x] Configuración centralizada.
- [x] Separación de responsabilidades.

---

## 🚀 Versión 2.0

- [ ] Carga dinámica de documentos desde la interfaz.
- [ ] Reindexación automática de la base documental.
- [ ] Historial persistente de conversaciones.
- [ ] Soporte para múltiples bases de conocimiento.
- [ ] Gestión de usuarios y autenticación.
- [ ] Panel de administración.

---

## 🔮 Visión futura

- [ ] Integración mediante API REST.
- [ ] Despliegue con Docker.
- [ ] Integración con bases de datos corporativas.
- [ ] Soporte para documentos Word, Excel y PowerPoint.
- [ ] Búsqueda híbrida (Hybrid Search).
- [ ] Re-ranking de resultados.
- [ ] Integración con OCR para documentos escaneados.
- [ ] Dashboard de métricas y uso.
- [ ] Agentes especializados para distintos dominios.

---

## 📈 Estado del proyecto

| Área | Estado |
|------|:------:|
| Funcionalidad | ✅ Completa |
| Arquitectura | ✅ Completa |
| Interfaz | ✅ Completa |
| Documentación | 🚧 En desarrollo |
| Deploy | 🚧 Pendiente |
| Próximas mejoras | 📅 Planificadas |

# 👨‍💻 Autor

## Adolfo Puentes Hormazabal

Analista de Aplicaciones y estudiante de **Ingeniería en Informática**, apasionado por la automatización de procesos, la Inteligencia Artificial Generativa y el desarrollo de soluciones que optimicen procesos empresariales.

ORION AI representa la aplicación práctica de conocimientos en **Retrieval-Augmented Generation (RAG)**, **Large Language Models (LLMs)** y desarrollo de aplicaciones con Python, integrando tecnologías modernas para construir asistentes inteligentes basados en documentación.

### 📫 Contacto

- 💼 LinkedIn: https://www.linkedin.com/in/adolfopuentes/
- 💻 GitHub: https://github.com/deivosarthur
- 📂 Proyecto: https://github.com/deivosarthur/orion-ai

---

> *"La tecnología genera mayor valor cuando transforma la información en conocimiento útil para las personas."*

# 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**, lo que permite su uso, modificación y distribución respetando los términos establecidos en dicha licencia.

Para más información, consulta el archivo [LICENSE](LICENSE).

---

# 🙏 Agradecimientos

Este proyecto fue desarrollado como parte del programa **Oracle Next Education (ONE)** en colaboración con **Alura Latam**, aplicando conocimientos en Inteligencia Artificial Generativa y arquitecturas RAG.

Un agradecimiento especial a las tecnologías y herramientas que hicieron posible este proyecto:

- Oracle Next Education (ONE)
- Alura Latam
- Google Gemini
- LangChain
- FAISS
- Streamlit
- Python
- Git & GitHub

---

# ⭐ Apoya el proyecto

Si ORION AI te ha resultado útil o interesante, considera darle una ⭐ al repositorio. Tu apoyo ayuda a dar visibilidad al proyecto y motiva el desarrollo de nuevas funcionalidades.

---

<div align="center">

**Gracias por visitar ORION AI.**

*Transformando documentos en conocimiento inteligente.*

</div>