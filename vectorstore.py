# from langchain.vectorstores import FAISS
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores import Chroma
from langchain_community.vectorstores import Pinecone

def create_vector_store(chunks, embeddings):
    return FAISS.from_documents(chunks, embeddings)