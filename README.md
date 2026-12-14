# RAG-Powered Youtube Assistant
**Author:** Sudhir Sharma<br>
**License:** MIT<br>
<!--
![Python](https://img.shields.io/badge/Python-3.11-blue)
![AI](https://img.shields.io/badge/AI-RAG-green)
![LLM](https://img.shields.io/badge/LLM-LangChain-orange)
![Status](https://img.shields.io/badge/Status-Development-yellow) 
-->
## 
## Problem Statement
Users often struggle to locate specific information or extract key insights from long-form YouTube content, such as podcasts and lectures that can last 2-3 hours. This makes the process time-consuming and inefficient for viewers who need quick answers to specific questions or a concise summary of the video.



## Project Overview
![Python](https://img.shields.io/badge/Python-3.11-blue)
![AI](https://img.shields.io/badge/AI-RAG-green)
![LLM](https://img.shields.io/badge/LLM-LangChain-orange)
![Status](https://img.shields.io/badge/Status-Development-yellow) 

RAG-Powered YouTube Assistant is an AI-powered application that enables users to interact with YouTube videos and podcasts using natural language. The project implements a Retrieval-Augmented Generation (RAG) architecture to help users quickly find relevant information from lengthy video content without having to watch the entire recording manually.

The application extracts YouTube video transcripts, processes and splits the text into smaller chunks, generates vector embeddings, and stores them in a FAISS vector database. When a user submits a question, the retriever searches the vector store for the most relevant transcript segments and provides this contextual information to a Large Language Model (LLM). The LLM then generates accurate, context-aware responses based on the video content.

By combining transcript retrieval with generative AI, the assistant allows users to explore long podcasts, interviews, educational videos, and discussions in a fast and efficient manner. In addition to answering questions, the system provides relevant timestamps that enable users to navigate directly to the specific section of the video where a topic was discussed.

### Example Use Case

Instead of watching a three-hour podcast to find a discussion about Artificial Intelligence, users can simply ask:

**"What did the speaker say about Artificial Intelligence?"**

The assistant retrieves the most relevant transcript segments, generates a concise summary of the discussion, and provides the corresponding timestamps, allowing users to jump directly to the relevant part of the video.

## ✨ Key Features

- Extracts and processes transcripts from YouTube videos.
- Implements Retrieval-Augmented Generation (RAG) for context-aware question answering.
- Generates embeddings and stores them in a FAISS vector database for efficient semantic search.
- Retrieves relevant transcript segments based on user queries.
- Answers questions grounded in video content using a Large Language Model (LLM).
- Provides timestamps for quick navigation to relevant video sections.
- Generates concise summaries of key topics and discussions.
- Reduces the time and effort required to search through lengthy podcasts and videos.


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
| Interface | Streamlit |

## 📂 Project Structure

```text
RAG-Powered-YouTube-Assistant/
│
├── docs/
│   └── images/
│       └── rag-architecture.png
│
├── src/
│   ├── document_ingestion.py
│   │
│   └── vectorstore/
│       └── Gfr50f6ZBvo/
│           ├── index.faiss
│           └── index.pkl
│
│
├── .env.example
├── .gitignore
├── requirements.txt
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

## How to Run

```bash
document_ingestion.py
```

## Example Usage

**Input:**

YouTube Video URL

**User Query:**

"What are the main concepts explained in this video?"

**Output:**

The application retrieves relevant transcript chunks and generates an answer using the LLM.

## Future Enhancements

- Support multiple YouTube videos.
- Add conversational memory.
- Implement hybrid search.
- Add reranking for improved retrieval.
- Implement source citations and timestamps.
- Deploy the application using Docker and cloud services.

## Contributing

Contributions, issues, and feature requests are welcome.

## License

This project is licensed under the MIT License.

## 📚 References

- LangChain Documentation
- OpenAI Documentation
- ChromaDB Documentation
- Retrieval-Augmented Generation (RAG) Research
