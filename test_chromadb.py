from src.loaders.document_loader import load_documents
from src.utils.chunking import split_documents
from src.embeddings.embedding_model import get_embedding_model
from src.vectorstore.chroma_db import create_vector_store


documents = load_documents()

chunks = split_documents(documents)

embedding_model = get_embedding_model()

vector_db = create_vector_store(chunks, embedding_model)

print("\nTotal vectors stored successfully!")