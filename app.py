import streamlit as st
from config import client

st.set_page_config(page_title="Luffy Chatbot", page_icon="🧪", layout="wide")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.title("🧪 Luffy Chatbot")
mode = st.sidebar.selectbox(
    "Learning Mode",
    ["Beginner", "Intermediate", "Advanced"]
)

temperature = st.sidebar.slider("Creativity", 0.1, 1.0, 0.7)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.title("🚀Luffy Chatbot - ML Learning Assistant")

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask your question...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    system_prompt = f"You are an expert Machine Learning tutor. Explain in {mode} level with examples and code."

    messages = [
        {"role": "system", "content": system_prompt}
    ] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=messages,
                temperature=temperature,
            )

            answer = response.choices[0].message.content
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})