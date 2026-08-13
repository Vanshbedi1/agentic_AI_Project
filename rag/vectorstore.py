from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "BAAI/bge-base-en-v1.5"

def create_vectorstore(documents):
    embeddings = HuggingFaceEmbeddings(
        model_name = MODEL_NAME
    )

    vectorstores = FAISS.from_documents(
        documents,
        embeddings
    )

    return vectorstores
    