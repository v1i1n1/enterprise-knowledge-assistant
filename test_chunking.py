from src.loaders.document_loader import load_documents
from src.utils.chunking import split_documents

documents = load_documents()

chunks = split_documents(documents)

print(f"\nTotal Chunks: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0].page_content)

print("\nMetadata:")
print(chunks[0].metadata)