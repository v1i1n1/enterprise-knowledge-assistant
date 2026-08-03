# ============================================
# File Name : chain.py
# Purpose   : RAG Chain using Ollama
# ============================================

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


def get_rag_chain():

    llm = ChatOllama(

        model="llama3.2",

        temperature=0

    )

    prompt = ChatPromptTemplate.from_template(
        """
You are a helpful AI assistant.

Answer ONLY from the provided context.

If the answer is not found in the context, reply:

"I couldn't find that information in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""
    )

    chain = prompt | llm

    return chain