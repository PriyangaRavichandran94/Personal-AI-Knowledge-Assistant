import os

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader
)


def save_uploaded_file(uploaded_file):
    """
    Save uploaded file into the data folder.
    """

    os.makedirs("data", exist_ok=True)

    file_path = os.path.join("data", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


def load_documents(uploaded_files):

    documents = []

    for uploaded_file in uploaded_files:

        file_path = save_uploaded_file(uploaded_file)

        extension = uploaded_file.name.split(".")[-1].lower()

        if extension == "pdf":
            loader = PyPDFLoader(file_path)

        elif extension == "docx":
            loader = Docx2txtLoader(file_path)

        elif extension == "txt":
            loader = TextLoader(file_path, encoding="utf-8")

        elif extension == "csv":
            loader = CSVLoader(file_path)

        elif extension in ["xlsx", "xls"]:
            loader = UnstructuredExcelLoader(file_path)

        else:
            continue

        docs = loader.load()

        documents.extend(docs)

    return documents