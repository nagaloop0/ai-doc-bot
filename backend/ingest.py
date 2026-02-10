# How come ill be supporting the lang chain community?
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os


# A snail also learns everything learns fast - whats the difference then ?


os.environ["GOOGLE_API_KEY"] = "AIzaSyDrwhss_ONkk-lX9PEDntT-DmZWSx7-Nj8"

def ingest(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()



    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    # Why are we using FAISS ?
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local("vectorstore")

# How come python is detecting this and running from the backend ..?
if __name__ == "__main__":
    # This is just for testing - you don't need to run this directly
    # Use the /upload endpoint instead
    ingest("../data/sample.pdf")
    