import chromadb
from chromadb.config import Settings

import chromadb

client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_or_create_collection(name="my_collection")
collection.add(
    ids=["tokyo-1", "db-1", "rag-1"],
    documents=[
        "Koto-ku is a ward in Tokyo known for canals and modern neighborhoods.",
        "ChromaDB is a local-first vector database for embeddings and similarity search.",
        "RAG combines a retriever with a generator to ground responses in context."
    ],
    metadatas=[
        {"city": "Tokyo", "ward": "Koto"},
        {"topic": "vector-db"},
        {"topic": "rag"}
    ]
)

results = collection.query(
    query_texts=["What is ChromaDB?"],
    n_results=2
)

print(results)
