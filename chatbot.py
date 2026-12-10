import streamlit as st
from dotenv import load_dotenv
from langchain_community.llms import Ollama
load_dotenv()

st.title("Ollama Chatbot Demo Bot")
input_text = st.text_input("Enter your query")
model=Ollama(model='gemma2:2b')

if input_text:
    response=model.invoke(input_text)
    st.write(response)

