# 🤖 Enterprise Knowledge Assistant

An end-to-end Retrieval-Augmented Generation (RAG) application built using LangChain, ChromaDB, Ollama, and Streamlit.

The application allows users to ask questions from multiple data sources such as PDF, CSV, and Markdown files using semantic search and a local Large Language Model (Llama 3.2).

---

## 🚀 Features

- Multi-source document ingestion
- PDF Loader
- CSV Loader
- Markdown Loader
- Recursive Text Chunking
- HuggingFace Embeddings
- ChromaDB Vector Database
- Semantic Search
- LangChain Retriever
- Ollama (Llama 3.2)
- Streamlit Chat Interface
- Source Citations

---

## 🛠 Tech Stack

- Python
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Sentence Transformers
- Ollama
- Llama 3.2
- Streamlit
- Pandas
- PyPDF

---

## 📂 Project Structure

```text
enterprise-knowledge-assistant/

│── data/
│   ├── pdfs/
│   ├── csv/
│   └── markdown/
│
│── src/
│   ├── embeddings/
│   ├── loaders/
│   ├── rag/
│   ├── utils/
│   └── vectorstore/
│
│── main.py
│── streamlit_app.py
│── requirements.txt
│── README.md
```

---

## 🏗 Architecture

```text
PDF / CSV / Markdown
          │
          ▼
Document Loader
          │
          ▼
Chunking
          │
          ▼
Embeddings
          │
          ▼
ChromaDB
          │
          ▼
Retriever
          │
          ▼
Llama 3.2
          │
          ▼
Final Answer
```

---

## ▶️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Go to the project

```bash
cd enterprise-knowledge-assistant
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run streamlit_app.py
```

---

## 📸 Screenshots

(Add screenshots here)

- Home Screen
- Chat Interface
- Source Citations

---

## 📌 Future Enhancements

- Website Loader
- SQL Database Loader
- Conversation Memory
- Metadata Filtering
- Incremental Document Updates
- RAG Evaluation (Ragas & DeepEval)
- Authentication
- Docker Deployment

---

## 👨‍💻 Author

Vinodh Raj