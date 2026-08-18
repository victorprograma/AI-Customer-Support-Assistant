import os
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# -----------------------------
# CONFIGURACIÓN
# -----------------------------

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# ESTADO DE LA APLICACIÓN
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:
    st.title("🤖 AI Support")

    st.caption("Customer Support Assistant")

    st.divider()

    st.subheader("Panel")

    total_messages = len(st.session_state.messages)

    st.metric(
        "Mensajes",
        total_messages
    )

    st.divider()

    if st.button("🗑️ Nueva conversación", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Proyecto de portfolio · Python + Streamlit + OpenAI")

# -----------------------------
# INTERFAZ PRINCIPAL
# -----------------------------

st.title("💬 AI Customer Support Assistant")

st.write(
    "Asistente inteligente para atención al cliente."
)

st.info(
    "Esta primera versión prueba la interfaz y el sistema de conversaciones."
)

# -----------------------------
# MOSTRAR HISTORIAL
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        st.caption(message["time"])

# -----------------------------
# INPUT DEL USUARIO
# -----------------------------

prompt = st.chat_input(
    "Escribí tu consulta..."
)

if prompt:

    current_time = datetime.now().strftime("%H:%M")

    # Guardar mensaje del usuario
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
            "time": current_time
        }
    )

    # Mostrar mensaje del usuario
    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(current_time)

    # Crear historial para darle memoria a la IA
    conversation = []

    for msg in st.session_state.messages:
        conversation.append(
            {
                "role": msg["role"],
                "content": msg["content"]
            }
        )

    # UNA SOLA llamada a OpenAI
    try:
        ai_response = client.responses.create(
            model="gpt-5.5",
            instructions="""
Sos un asistente profesional de atención al cliente.

Respondé siempre en español.

Tu tarea es:
- entender qué necesita el cliente;
- responder de forma clara, amable y profesional;
- ayudar con consultas comerciales y de soporte;
- no inventar precios, políticas o información que no conozcas;
- pedir más información cuando sea necesario;
- indicar cuando una consulta requiere atención humana.

Mantené las respuestas relativamente breves.
""",
            input=conversation
        )

        response = ai_response.output_text

    except Exception as e:
        print("ERROR OPENAI:", e)

        response = (
            "Lo siento, en este momento no pude procesar tu consulta. "
            "Por favor intentá nuevamente."
        )

    # Guardar UNA respuesta del asistente
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "time": current_time
        }
    )

    # Mostrar UNA respuesta del asistente
    with st.chat_message("assistant"):
        st.markdown(response)
        st.caption(current_time)