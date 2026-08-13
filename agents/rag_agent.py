from rag.ingestion import load_documents
from rag.vectorstore import create_vectorstore
from models.bitnet import ask_bitnet

vectorstore = None

def build_rag(pdf_path: str):

    global vectorstore

    documents = load_documents(pdf_path)

    vectorstore = create_vectorstores(documents)

    return "RAG databases created successfully"

def rag_agent(question: str):

    if vectorstore in None:
        return"please upload and index a PDF First"

    documents = vectorstore.similarity_search(
        question,
        k=4
    )

    context ="\n\n".join(
        document.page_content
        for doc in documents
    )

    prompt=f"""
You are general agent.
who is expert in get the context from retrived document 
and give reponse in two lines.

Context:
{context}

Question:
{question}

Answer:
"""

    return ask_bitnet(prompt)
