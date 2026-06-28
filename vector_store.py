import os

from langchain_community.vectorstores import FAISS


INDEX_PATH = "faiss_index"


def create_vector_store(chunks, embedding_model):
    """
    Create a FAISS vector database from document chunks.
    """

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model
    )

    os.makedirs(INDEX_PATH, exist_ok=True)

    vector_store.save_local(INDEX_PATH)

    return vector_store


def load_vector_store(embedding_model):
    """
    Load an existing FAISS index.
    """

    vector_store = FAISS.load_local(
        INDEX_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vector_store