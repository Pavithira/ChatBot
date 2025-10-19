from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

load_dotenv()

# Streamlit page setup

st.set_page_config(    
    page_title= "Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title(" 🗨️ Generative AI chatbot")

# Initiate chat history

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Show chat history on screen

for messages in st.session_state.chat_history:
    with st.chat_message(messages["role"]):
        st.markdown(messages["content"])
        
# User Initiation

llm  = ChatGroq(
    model = "llama-3.3-70b-versatile", #llama-3.1-8b-instant
    temperature = 0.0
)

user_prompt  = st.chat_input("Ask chatbot...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role" : "user", "content" : user_prompt})
    
    response = llm.invoke(
        input  = [{"role" : "system" ,"content" : "You are a helpful chatbot assistant. Be concise and accurate." }, *st.session_state.chat_history]
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role" : "assistant" , "content" : assistant_response})
    
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
    
    
