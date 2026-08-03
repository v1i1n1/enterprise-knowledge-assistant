from src.embeddings.embedding_model import get_embedding_model
from src.rag.retriever import get_retriever
from src.rag.chain import get_rag_chain

embedding_model = get_embedding_model()

retriever = get_retriever(embedding_model)

chain = get_rag_chain()

question = input("Ask a question: ")

docs = retriever.invoke(question)

context = "\n\n".join([doc.page_content for doc in docs])

response = chain.invoke(
    {
        "context": context,
        "question": question
    }
)

print("\n" + "=" * 60)
print("Answer")
print("=" * 60)

print(response.content)

print("\n" + "=" * 60)
print("Sources")
print("=" * 60)

for doc in docs:
    print(doc.metadata)