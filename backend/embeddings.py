from sentence_transformers import SentenceTransformer
from markdown_loader import load_markdown_files
from text_chunker import chunk_markdown

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings():
    # Load markdown documents
    documents = load_markdown_files()

    # Convert documents into chunks
    chunks = chunk_markdown(documents)

    # Get text only
    texts = [chunk["content"] for chunk in chunks]

    # Generate embeddings
    embeddings = model.encode(texts)

    return chunks, embeddings


if __name__ == "__main__":
    chunks, embeddings = create_embeddings()

    print(f"Total Chunks: {len(chunks)}")
    print(f"Embedding Shape: {embeddings.shape}")

    print("\nFirst Chunk:")
    print(chunks[0]["content"])

    print("\nFirst Embedding (first 10 values):")
    print(embeddings[0][:10])