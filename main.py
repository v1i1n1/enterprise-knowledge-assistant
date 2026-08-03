# ============================================
# File Name : main.py
# Purpose   : Main RAG Application
# ============================================

from src.loaders.document_loader import load_documents
from src.utils.chunking import split_documents
from src.embeddings.embedding_model import get_embedding_model
from src.vectorstore.chroma_db import create_vector_store
from src.rag.retriever import get_retriever
from src.rag.chain import get_rag_chain


class EnterpriseKnowledgeAssistant:

    def __init__(self):

        print("=" * 60)
        print("Initializing Enterprise Knowledge Assistant...")
        print("=" * 60)

        # Load documents
        self.documents = load_documents()

        # Split into chunks
        self.chunks = split_documents(self.documents)

        # Embedding model
        self.embedding_model = get_embedding_model()

        # Vector database
        self.vector_db = create_vector_store(
            self.chunks,
            self.embedding_model
        )

        # Retriever
        self.retriever = get_retriever(
            self.embedding_model
        )

        # LLM Chain
        self.chain = get_rag_chain()

        print("\nSystem Ready!")

    def ask(self, question):

        docs = self.retriever.invoke(question)

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        response = self.chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return response.content, docs


def main():

    assistant = EnterpriseKnowledgeAssistant()

    print("\nType 'exit' to quit.\n")

    while True:

        question = input("You : ")

        if question.lower() == "exit":
            break

        answer, docs = assistant.ask(question)

        print("\nAssistant:\n")

        print(answer)

        print("\nSources:")

        for doc in docs:
            print("-", doc.metadata)


if __name__ == "__main__":
    main()