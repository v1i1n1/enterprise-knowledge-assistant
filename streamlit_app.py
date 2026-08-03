import streamlit as st

from main import EnterpriseKnowledgeAssistant

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Knowledge Assistant")

st.write("Ask questions from your PDF, CSV and Markdown documents.")

# -----------------------------
# Load Assistant Only Once
# -----------------------------

@st.cache_resource
def load_assistant():

    return EnterpriseKnowledgeAssistant()


assistant = load_assistant()

# -----------------------------
# Chat History
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# -----------------------------
# User Input
# -----------------------------

question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    answer, docs = assistant.ask(question)

    with st.chat_message("assistant"):

        st.markdown(answer)

        st.markdown("### 📚 Sources")

        for doc in docs:

            st.write(doc.metadata)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )