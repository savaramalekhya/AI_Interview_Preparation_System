import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_community.vectorstores import Chroma

from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = Chroma(
    persist_directory="vector_store",
    embedding_function=embedding_model
)

retriever = vector_db.as_retriever()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant"
)


def retrieve_content(query):

    documents = retriever.invoke(query)

    context = ""

    for doc in documents:
        context += doc.page_content + "\n"

    return context


def generate_questions(prompt):

    response = llm.invoke(prompt)

    return response.content