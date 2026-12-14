# 🎥 YouTube Video RAG Application

![Python](https://img.shields.io/badge/Python-3.11-blue)
![AI](https://img.shields.io/badge/AI-RAG-green)
![LLM](https://img.shields.io/badge/LLM-LangChain-orange)
![Status](https://img.shields.io/badge/Status-Development-yellow)

## 📌 Project Overview

This project implements a Retrieval-Augmented Generation (RAG) application that allows users to interact with YouTube video content using natural language.

The application extracts video transcripts, processes and splits the text into smaller chunks, generates embeddings, and stores them in a vector database.

When a user submits a question, the retriever searches for relevant information and provides contextual information to the Large Language Model (LLM) to generate an accurate response.

## 🎯 Objectives

- Extract transcripts from YouTube videos.
- Process and split video transcripts into chunks.
- Generate vector embeddings.
- Store embeddings in a vector database.
- Retrieve relevant context based on user queries.
- Generate contextual answers using an LLM.

## ✨ Key Features

- YouTube video transcript extraction.
- Intelligent text chunking.
- Semantic search using vector embeddings.
- Context-aware information retrieval.
- LLM-powered question answering.
- Retrieval-Augmented Generation architecture.

## 🏗️ Architecture

The application follows a Retrieval-Augmented Generation architecture.

![RAG Architecture](docs/images/rag-architecture.png)

### Workflow

1. **YouTube Video:** Provides the source content.
2. **Document Loader:** Extracts the video transcript.
3. **Text Splitting:** Divides transcripts into manageable chunks.
4. **Embedding Generation:** Converts text chunks into vector representations.
5. **Vector Database:** Stores embeddings and metadata.
6. **Retrievers:** Finds relevant chunks based on user queries.
7. **LLM:** Generates answers using retrieved context.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Framework | LangChain |
| LLM | OpenAI / Other LLM |
| Embedding Model | OpenAI Embeddings |
| Vector Database | ChromaDB / FAISS |
| Data Source | YouTube |
| Interface | Streamlit (if applicable) |

## 📂 Project Structure

```text
youtube-rag-project/
│
├── data/
│   └── transcripts/
│
├── docs/
│   └── images/
│       └── rag-architecture.png
│
├── notebooks/
│   └── rag_experiment.ipynb
│
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag_pipeline.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── app.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd youtube-rag-project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key
```

Never commit your actual API keys to GitHub.

## 🚀 How to Run

```bash
python app.py
```

## 💡 Example Usage

**Input:**

YouTube Video URL

**User Query:**

"What are the main concepts explained in this video?"

**Output:**

The application retrieves relevant transcript chunks and generates an answer using the LLM.

## 🔮 Future Enhancements

- Support multiple YouTube videos.
- Add conversational memory.
- Implement hybrid search.
- Add reranking for improved retrieval.
- Implement source citations and timestamps.
- Deploy the application using Docker and cloud services.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

## 📄 License

This project is licensed under the MIT License.

## 📚 References

- LangChain Documentation
- OpenAI Documentation
- ChromaDB Documentation
- Retrieval-Augmented Generation (RAG) Research
