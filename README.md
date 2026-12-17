# RAG Course: Advanced Retrieval-Augmented Generation

Welcome to the **RAG Course** project repository! This project serves as a comprehensive guide and implementation laboratory for building production-level Agentic AI applications using **Retrieval-Augmented Generation (RAG)**, **LangChain**, and **LangGraph**.

## Project Overview

This repository demonstrates the evolution of RAG pipelines, from basic ingestion to advanced, production-ready systems featuring streaming, citation, and history-based query processing.

### Visual Workflow
The project architecture is organized as follows:

![Traditional vs Modern RAG](Public/RAG.png)
*Figure 1: Traditional RAG vs. Vectorless RAG approaches.*

![RAG Architecture](Public/Rag%20working.jpg)
*Figure 2: Comprehensive RAG system architecture.*

**RAG Pipeline Implementations:**
1.  **Ingestion Pipeline**: Focuses on data processing, where raw documents (PDFs/text) are loaded, split into meaningful chunks, and embedded using SentenceTransformers to be stored efficiently in ChromaDB.
2.  **Augmentation Pipeline**: Handles the retrieval of semantically relevant context based on user queries, applying score-based filtering to ensure only high-quality information is passed to the LLM prompt.
3.  **Generation Pipeline**: Processes the augmented prompt through the LLM (e.g., Groq) to synthesize context-aware, hallucination-reduced answers, incorporating advanced features like streaming, source citations, chat history, and automated summarization.

![Hybrid RAG Strategy](Public/HybridRAG.jpg)
*Figure 3: Hybrid RAG strategy for enhanced retrieval performance.*

## Key Features

- **Data Ingestion**: Seamless ingestion of PDFs and text files into a vector store.
- **Advanced Retrieval**: Implementing sophisticated retrieval mechanisms with score filtering and hybrid strategies.
- **Agentic Integration**: Leveraging LangChain and LangGraph to build modular, agentic RAG components.
- **Advanced Pipeline**: A production-ready pipeline that supports:
    - **Streaming responses**: Real-time output generation.
    - **Citations**: Accurate source attribution for every answer.
    - **History/Summarization**: Context-aware queries and answer summarization.

## Getting Started

### Prerequisites
- Python >= 3.14
- API Keys: `GROQ_API_KEY`, `LANGSMITH_API_KEY`

### Setup
1. Clone the repository.
2. Install dependencies (using `uv` or `pip`):
   ```bash
   pip install -r requirements.txt
   ```
3. Configure your environment variables in `.env`:
   ```env
   GROQ_API_KEY=YOUR_API_KEY
   LANGSMITH_API_KEY=YOUR_API_KEY
   LANGSMITH_PROJECT=RAG-Course
   ```

## Repository Structure
- `notebook/`: Jupyter notebooks demonstrating step-by-step implementation of RAG pipelines.
- `data/`: Storage for PDFs and processed vector data.
- `src/rag_course/`: Core Python modules for the project.
- `Public/`: Architectural diagrams and visual assets.

---

