import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="FinBot RAG", page_icon="📄")
st.title("📄 FinBot RAG - Consulta de Documentos")
st.caption("Haz preguntas sobre el manual de productos de Banregio")

@st.cache_resource
def cargar_documentos():
    loader = PyPDFLoader("banregio_manual.pdf")
    documentos = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    fragmentos = splitter.split_documents(documentos)
    
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    
    vectorstore = FAISS.from_documents(fragmentos, embeddings)
    return vectorstore

with st.spinner("Cargando documento..."):
    vectorstore = cargar_documentos()

st.success("Documento cargado correctamente")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Pregunta sobre los productos de Banregio..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    docs_relevantes = vectorstore.similarity_search(prompt, k=3)
    contexto = "\n".join([doc.page_content for doc in docs_relevantes])

    messages = [
        {
            "role": "system",
            "content": f"""Eres un asistente financiero de Banregio. 
            Responde UNICAMENTE basandote en el siguiente contexto del manual:
            
            {contexto}
            
            Si la respuesta no esta en el contexto, di que no tienes esa informacion en el manual."""
        },
        {"role": "user", "content": prompt}
    ]

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        answer = response.choices[0].message.content
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})