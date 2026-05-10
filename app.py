import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="FinBot", page_icon="🏦")
st.title("🏦 FinBot - Asistente Financiero")
st.caption("Asistente inteligente para servicios bancarios en México")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """Eres un asistente financiero inteligente para un banco mexicano.
            Tu nombre es FinBot. Ayudas a clientes y empleados con preguntas sobre
            productos financieros, créditos, inversiones y servicios bancarios.
            Respondes siempre en español, de forma clara, profesional y concisa."""
        }
    ]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

if prompt := st.chat_input("Escribe tu pregunta..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )
        answer = response.choices[0].message.content
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})