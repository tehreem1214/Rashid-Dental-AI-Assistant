import faiss
import numpy as np

from embeddings import create_embeddings


def build_faiss_index():
    chunks, embeddings = create_embeddings()

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index, chunks


if __name__ == "__main__":
    index, chunks = build_faiss_index()

    print("FAISS Index Created Successfully!")
    print("Total Chunks Indexed:", index.ntotal)