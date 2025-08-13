from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

def create_retriever():
    text_path = "docs/sample.txt"  # Make sure this file exists with text content

    loader = TextLoader(text_path)
    docs = loader.load()

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    vectorstore = Chroma.from_documents(docs, embeddings)

    return vectorstore.as_retriever()

def get_relevant_docs(query, retriever):
    return retriever.get_relevant_documents(query)
