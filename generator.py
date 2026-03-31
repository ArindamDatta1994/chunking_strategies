def generate_answer(query, docs):
    context = "\n".join([doc.page_content for doc in docs])
    
    return f"""
Question: {query}

Context:
{context}

Answer:
Based on the context, {context}
"""