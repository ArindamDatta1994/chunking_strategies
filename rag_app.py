# rag_app.py
import sys
from loader import load_data
from chunking import token_chunking, semantic_chunking
from embedding import get_embeddings
from vectorstore import create_vector_store
from retrieval import retrieve_docs
from generator import generate_answer

def main():
    query = sys.argv[1]

    docs = load_data()

    # Try both strategies
    token_chunks = token_chunking(docs)
    semantic_chunks = semantic_chunking(docs)

    print(f"\nToken chunks: {len(token_chunks)}")
    print(f"Semantic chunks: {len(semantic_chunks)}")

    embeddings = get_embeddings()

    vectorstore = create_vector_store(token_chunks, embeddings)

    retrieved_docs = retrieve_docs(vectorstore, query)

    answer = generate_answer(query, retrieved_docs)

    print("\nFinal Answer:\n", answer)

if __name__ == "__main__":
    main()