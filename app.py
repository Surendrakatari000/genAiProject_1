# app.py
import streamlit as st
from dotenv import load_dotenv
import os
from test_inference import get_llm_response # Import the backend function

# --- Page Configuration ---
st.set_page_config(page_title="LLM Playground", layout="centered")
st.title("LLM Playground") # Title as per project description
st.divider()

# --- Load API Key ---
load_dotenv()
HF_token = os.getenv("HUGGING_FACE")
if not HF_token:
    st.error("Hugging Face API token not found. Please set it in your .env file.")
    st.stop()

# --- Sidebar Elements ---
with st.sidebar:
    st.header("Controls")
    
    # Model selection dropdown [cite: 35]
    selected_model = st.selectbox(
        label="Choose LLM",
        options=["mistralai/Mistral-7B-Instruct-v0.2", "mistralai/Mistral-7B-Instruct-v0.1"]
    )

    # Clear chat button [cite: 30]
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    # Prepare file content for export
    if "messages" in st.session_state and st.session_state.messages:
        chat_export = "\n".join([f"{msg['role'].capitalize()}: {msg['content']}" for msg in st.session_state.messages])
        st.download_button(
            label="Export Conversation", # [cite: 38]
            data=chat_export,
            file_name=f"conversation_{selected_model.replace('/', '_')}.txt",
            mime="text/plain"
        )
    else:
        st.info("Chat history is empty.")

# --- Chat History Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display Existing Chat Messages ---
for message in st.session_state.messages:
    # Use st.chat_message for proper UI and avatars [cite: 36]
    with st.chat_message(message["role"], avatar="🧑" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"]) # Use markdown for better formatting [cite: 37]

# --- Handle User Input ---
if user_prompt := st.chat_input("What is your question?"):
    # Add user message to session state and display it
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_prompt)

    # Generate and display AI response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."): # Optional enhancement 
            response_placeholder = st.empty()
            full_response = ""
            # Stream the response from the LLM
            for chunk in get_llm_response(user_prompt, selected_model, st.session_state.messages):
                full_response += chunk
                response_placeholder.markdown(full_response + "▌") # Adds a typing cursor
            response_placeholder.markdown(full_response)
    
    # Add the final AI response to session state
    st.session_state.messages.append({"role": "assistant", "content": full_response})