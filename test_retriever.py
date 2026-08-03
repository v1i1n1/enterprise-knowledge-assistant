from src.embeddings.embedding_model import get_embedding_model
from src.rag.retriever import get_retriever

embedding_model = get_embedding_model()

retriever = get_retriever(embedding_model)

question = input("Ask a question: ")

results = retriever.invoke(question)

print("\nRetrieved Chunks\n")

for i, doc in enumerate(results, start=1):

    print("=" * 50)

    print(f"Chunk {i}")

    print("=" * 50)

    print(doc.page_content)

    print("\nMetadata")

    print(doc.metadata)

    print()