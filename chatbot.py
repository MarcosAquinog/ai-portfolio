from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation_history = [
    {
        "role": "system",
        "content": """Eres un asistente financiero inteligente para un banco mexicano. 
        Tu nombre es FinBot. Ayudas a clientes y empleados con preguntas sobre 
        productos financieros, créditos, inversiones y servicios bancarios.
        Respondes siempre en español, de forma clara, profesional y concisa."""
    }
]

print("🏦 FinBot listo. Escribe 'salir' para terminar.\n")

while True:
    user_input = input("Tú: ")
    
    if user_input.lower() == "salir":
        print("¡Hasta luego!")
        break
    
    conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )
    
    assistant_message = response.choices[0].message.content
    
    conversation_history.append({
        "role": "assistant", 
        "content": assistant_message
    })
    
    print(f"\nFinBot: {assistant_message}\n")