import streamlit as st
from agent import ask_agent

st.set_page_config(page_title="AI Agent", page_icon="🤖")

st.title("🤖 AI Agent Chatbot")

user_input = st.text_input("Ask something")

if st.button("Send"):

    if user_input:
        response = ask_agent(user_input)
        st.write("AI:", response)