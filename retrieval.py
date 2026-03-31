def retrieve_docs(vectorstore, query):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
    return retriever.invoke(query)