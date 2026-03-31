# loader.py
# from langchain.document_loaders import TextLoader

from langchain_community.document_loaders import TextLoader

def load_data():
    loader = TextLoader("data.txt")
    return loader.load()