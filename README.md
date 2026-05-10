# AI Portfolio - Proyectos de Inteligencia Artificial

Proyectos desarrollados como parte de mi portafolio de AI Engineering,
enfocados en aplicaciones financieras con LLMs.

## Proyectos

### 1. FinBot - Chatbot Financiero
Asistente conversacional inteligente para servicios bancarios en México.

**Tecnologías:** Python, Groq, LangChain, Streamlit

**Características:**
- Conversación natural con memoria de contexto
- System prompt especializado en finanzas
- Interfaz web interactiva

**Cómo correrlo:**
```bash
streamlit run app.py
```

---

### 2. FinBot RAG - Consulta de Documentos
Sistema de Retrieval Augmented Generation que responde preguntas
basándose en documentos internos, simulando casos de uso bancario real.

**Tecnologías:** Python, Groq, LangChain, FAISS, HuggingFace, Streamlit

**Características:**
- Carga y procesamiento de documentos PDF
- Búsqueda semántica por similitud vectorial
- Respuestas basadas únicamente en el documento cargado
- Evita alucinaciones al limitar el contexto del modelo

**Cómo correrlo:**
```bash
streamlit run rag.py
```

---

## Setup

```bash
# Clonar repositorio
git clone https://github.com/tu-usuario/ai-portfolio.git
cd ai-portfolio

# Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar API key
cp .env.example .env
# Agregar tu GROQ_API_KEY en el archivo .env

```

## Stack
- **LLM:** Llama 3.3 70B via Groq
- **Framework:** LangChain
- **Vector Store:** FAISS
- **Embeddings:** HuggingFace Sentence Transformers
- **UI:** Streamlit