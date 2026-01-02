# 🛍️ Amazon Reviews RAG Chatbot

This project is a Retrieval-Augmented Generation (RAG) chatbot that answers questions based on **Amazon customer reviews**.

It uses:

- Gradio for chat UI  
- PostgreSQL / Supabase to store review data  
- LangChain for RAG pipeline  
- Hybrid Retrieval:
  - FAISS (semantic search)
  - BM25 (keyword search)
- Azure OpenAI for LLM responses and embeddings

The chatbot answers **strictly from reviews** and says "I don't know" if the answer is not present in the data.

---

## 🚀 Features

✔ Chatbot interface using Gradio  
✔ Connects to Supabase PostgreSQL database  
✔ Fetches Amazon reviews dynamically  
✔ Text is chunked for efficient retrieval  
✔ Hybrid search = **BM25 + FAISS embeddings**  
✔ Azure OpenAI LLM for final response  
✔ Environment variables secured using `.env`  
✔ Ensemble retriever improves accuracy  

---

## 🗂️ Project Structure

pronew/
│── app.py # main gradio chatbot app
│── apisetting.py # Azure OpenAI configuration
│── requirements.txt # dependencies
│── .env # environment secrets (NOT uploaded)
│── .gitignore # ignores env and cache files


---

## 🔑 Environment Variables (.env)

Create a `.env` file and add:

## 🧠 How It Works

1. Loads Amazon review data from PostgreSQL  
2. Splits text into chunks  
3. Embeds chunks using Azure OpenAI embeddings  
4. Builds FAISS vector database  
5. Uses BM25 for keyword retrieval  
6. Combines both using an **Ensemble Retriever**  
7. Azure OpenAI LLM generates final answer  


## ▶️ Running the Project Locally

### 1️⃣ Install dependencies

pip install -r requirements.txt

### 2️⃣ Run the app

### 3️⃣ Open browser

You will get a Gradio link like:

http://127.0.0.1:7860

---

## ☁️ Deployment Options

You can deploy to:

- Google Cloud Run  
- HuggingFace Spaces  
- Azure App Service  
- Railway / Render  

(ask and I can provide step-by-step)

---

## 🛡️ Security Notes

- Never commit `.env`
- Rotate keys if leaked
- Use SSL for database connections
- Restrict DB access IPs

---

## 🙌 Acknowledgements

- LangChain  
- Azure OpenAI  
- Supabase  
- Gradio  

---

## 📌 Future Improvements

- Add sentiment-specific Q&A  
- Add review upload option  
- Add Streamlit dashboard  
- Add feedback storage  
- Add evaluation metrics

---

## 👩‍💻 Author

**Keerthika**  
Final-year student — Machine Learning & LLM projects
