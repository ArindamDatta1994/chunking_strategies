from langchain_text_splitters import RecursiveCharacterTextSplitter

def token_chunking(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=40
    )
    return splitter.split_documents(docs)

def semantic_chunking(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", ".", " "]
    )
    return splitter.split_documents(docs)

def print_chunks(chunks, title):
    print(f"\n--- {title} ---")
    for i, c in enumerate(chunks):
        print(f"\nChunk {i+1}:\n{c.page_content}")