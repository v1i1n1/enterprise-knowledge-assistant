from src.embeddings.embedding_model import get_embedding_model

embedding_model = get_embedding_model()

vector = embedding_model.embed_query("Python is a programming language")

print(type(vector))

print(len(vector))

print(vector[:10])