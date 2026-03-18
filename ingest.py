import os
from pathlib import Path

from config import config

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
    CSVLoader,
    UnstructuredMarkdownLoader,
    UnstructuredHTMLLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


os.environ["OPENAI_API_KEY"] = config.OPENAI_API_KEY



def load_document(file_path):

    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        loader = PyPDFLoader(file_path)

    elif suffix == ".docx":
        loader = UnstructuredWordDocumentLoader(file_path)

    elif suffix == ".txt":
        loader = TextLoader(file_path)

    elif suffix == ".csv":
        loader = CSVLoader(file_path)

    elif suffix == ".md":
        loader = UnstructuredMarkdownLoader(file_path)

    elif suffix in [".html", ".htm"]:
        loader = UnstructuredHTMLLoader(file_path)

    else:
        print(f"Unsupported file type: {file_path}")
        return []

    return loader.load()




def load_all_documents(folder):

    docs = []

    for file in os.listdir(folder):

        file_path = os.path.join(folder, file)

        try:
            loaded = load_document(file_path)
            docs.extend(loaded)

            print(f"Loaded: {file}")

        except Exception as e:
            print(f"Error loading {file}: {e}")

    return docs



def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )

    return splitter.split_documents(documents)



def create_vector_store(chunks):

    embeddings = OpenAIEmbeddings(
        model=config.EMBEDDING_MODEL
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vectorstore



def save_vector_store(vectorstore):

    vectorstore.save_local(config.FAISS_PATH)

    print("FAISS index saved successfully")


def ingest():

    print("Loading documents...")

    docs = load_all_documents(config.DATA_FOLDER)

    print(f"Total documents loaded: {len(docs)}")

    print("Splitting documents...")

    chunks = split_documents(docs)

    print(f"Total chunks created: {len(chunks)}")

    print("Creating embeddings and FAISS index...")

    vectorstore = create_vector_store(chunks)

    save_vector_store(vectorstore)

    print("Ingestion completed successfully!")


if __name__ == "__main__":
    ingest()