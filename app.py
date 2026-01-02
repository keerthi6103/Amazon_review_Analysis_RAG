import os
import gradio as gr
import psycopg2
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from apisetting import llm, embeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

# load environment variables
load_dotenv()

def build_rag():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT"),
        sslmode="require"
    )

    cursor = conn.cursor()
    cursor.execute("SELECT title, review_text, sentiment FROM amazon_reviews")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    docs = [
        Document(
            page_content=review,
            metadata={"title": title, "sentiment": sentiment}
        )
        for title, review, sentiment in rows
    ]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    splits = splitter.split_documents(docs)

    vectorstore = FAISS.from_documents(splits, embeddings)
    semantic = vectorstore.as_retriever(search_kwargs={"k": 5})

    bm25 = BM25Retriever.from_documents(splits)
    bm25.k = 5

    retriever = EnsembleRetriever(
        retrievers=[bm25, semantic],
        weights=[0.4, 0.6]
    )

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
Answer strictly based on the reviews.
If not found, say you don't know.

Context:
{context}

Question:
{question}

Answer:
"""
    )

    return RetrievalQA.from_chain_type(
        llm=llm,  #Azure OpenAI / OpenAI 
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

qa = build_rag()

def chat(message, history):
    result = qa.invoke({"query": message})
    return result["result"]

gr.ChatInterface(
    fn=chat,
    title="Amazon Reviews RAG Chatbot",
    description="Ask questions about Amazon customer reviews"
).launch()
