from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils import get_embeddings
import os

class LegalRAG:
    def __init__(self):
        self.embeddings = get_embeddings()
        self.vector_store = Chroma(
            persist_directory="./data/chroma_db",
            embedding_function=self.embeddings
        )
    
    def add_document(self, file_path):
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(documents)
        self.vector_store.add_documents(chunks)
        self.vector_store.persist()
        return f"Added {len(chunks)} chunks from {file_path}"
    
    def search(self, query, k=5):
        results = self.vector_store.similarity_search(query, k=k)
        return results