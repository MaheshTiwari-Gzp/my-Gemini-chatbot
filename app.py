import streamlit as st
from google import genai

# Page title aur icon
st.set_page_config(page_title="Mahesh"s Study Chatbot", page_icon=" 🦚")
st.title("🦚 Mahesh's Study Chatbot")

# Streamlit Secrets se API key load karein (Security ke liye
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key = st.secrets["GEMINI_API_KEY"])

# Chat session aur message history ko memory mein save rakhein
if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash-lite")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Purane messages screen par dikhayein
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Naya user input lein
if prompt := st.chat_input("Apna sawal yahan likhein..."):
    # User ka message dikhayein aur save karein
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gemini se jawab lein aur dikhayein
    with st.chat_message("assistant"):
        response = st.session_state.chat.send_message(prompt)
        st.markdown(response.text)
   
    st.session_state.messages.append({"role": "assistant", "content": response.text})




