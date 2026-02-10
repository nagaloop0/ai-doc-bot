# may be ingest is for injecting the documents, rag is for rag version of the apparoach ..
# so rag is something which will get the recent relevant information, without the incorrect information

# how to build a custom rag model ..?
# naive rag, advanced rag, multi-query rag

# every search is getting to know about my location, how it can be avoided -- through how many places it is being crossed.



from langchain_community.vectorstores import FAISS
# how can we search in the terminal while developing ..?
from langchain_google_genai import ChatGoogleGenerativeAI
# how does vs codes routes through the library which we write ..?
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os

# whats the use of having the key, is it for verification?
os.environ["GOOGLE_API_KEY"] = "AIzaSyDrwhss_ONkk-lX9PEDntT-DmZWSx7-Nj8"

# use of this embeddings ?
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

# Calling the
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")


def ask(query):
    # Load the database only when needed (lazy loading)
    # This prevents errors when the server starts before any documents are uploaded
    try:
        db = FAISS.load_local("vectorstore", embeddings, allow_dangerous_deserialization=True)
    except Exception as e:
        return "Error: No documents have been uploaded yet. Please upload a PDF first using the /upload endpoint."
    
    docs = db.similarity_search(query, k=3)
    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
    Answer using the context below:

    {context}

    Question: {query}
    """


    return llm.invoke(prompt).content







