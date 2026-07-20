import numpy as np
from sentence_transformers import SentenceTransformer

from faiss_index import build_faiss_index

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Build FAISS index
index, chunks = build_faiss_index()


def retrieve(query, top_k=3):
    # Convert user query to embedding
    query_embedding = model.encode([query]).astype("float32")

    # Search similar chunks
    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results


if __name__ == "__main__":

    question = "What is the appointment policy?"

    results = retrieve(question)

    print("\nQuestion:")
    print(question)

    print("\nRetrieved Chunks:")

    for i, chunk in enumerate(results, start=1):
        print("\n" + "=" * 60)
        print(f"Result {i}")
        print("Source:", chunk["source"])
        print(chunk["content"])