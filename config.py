import os
from dotenv import load_dotenv


load_dotenv()


class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

    DATA_FOLDER = os.getenv("DATA_FOLDER", "company_documents")
    FAISS_PATH = os.getenv("FAISS_PATH", "db")

    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 800))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))
    
config = Config()
