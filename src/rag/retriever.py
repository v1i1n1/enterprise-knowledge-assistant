# ============================================
# File Name : retriever.py
# Purpose   : Retrieve relevant documents
# ============================================

from langchain_chroma import Chroma


def get_retriever(embedding_model):

    vector_db = Chroma(

        persist_directory="vectorstore",

        embedding_function=embedding_model

    )

    retriever = vector_db.as_retriever(

        search_kwargs={"k": 3}

    )

    return retriever