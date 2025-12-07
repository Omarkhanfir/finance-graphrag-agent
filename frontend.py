import streamlit as st
import requests

# Page Config
st.set_page_config(page_title="Finance AI Agent", page_icon="💰")

# Title and Intro
st.title("💰 Finance GraphRAG Agent")
st.markdown("""
Welcome! Ask questions about our financial database.
**Examples:**
- *Who is the CEO of TechNova?* (Graph Search)
- *Find me companies that do Artificial Intelligence.* (Vector Search)
""")

# Chat History Session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Ask a question..."):
    # 1. Show User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Call the Agent API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Send request to your FastAPI server
                response = requests.post("http://127.0.0.1:8000/ask", json={"question": prompt})
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received.")
                else:
                    answer = f"Error: Server returned {response.status_code}"
                
                st.markdown(answer)
                
                # Save Assistant Message
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"Could not connect to server. Is python server.py running? Error: {e}")