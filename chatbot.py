import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM

load_dotenv()

st.title("Ollama Chatbot Demo Bot")
model = OllamaLLM(model="gemma2:2b")

with st.form("chat_form"):
    input_text = st.text_input("Enter your query")
    submitted = st.form_submit_button("Ask")

if submitted and input_text:
    try:
        with st.spinner("Thinking..."):
            response = model.invoke(input_text)
        st.write(response)
    except Exception as e:
        st.error(f"Error: {e}")
