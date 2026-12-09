# Enterprise Document Intelligence Assistant

An AI-powered Multi-Agent Retrieval-Augmented Generation (RAG) application that enables users to upload enterprise documents and interact with them using natural language queries.

## Project Overview

Enterprise Document Intelligence Assistant combines document ingestion, semantic retrieval, vector databases, Retrieval-Augmented Generation (RAG), and Multi-Agent AI workflows to deliver intelligent document search and question-answering capabilities.

The application allows users to upload documents in multiple formats, automatically create a searchable knowledge base, and retrieve relevant information through a simple conversational interface.

Using LangGraph-based agent orchestration, ChromaDB vector storage, and Google Gemini 2.5 Flash, the solution provides context-aware, grounded responses based on uploaded document content while reducing the risk of unsupported or hallucinated outputs.

________________________________________
## Key Features

* **Multi-Agent Architecture** – LangGraph-based workflow with Planner, Retrieval, Reasoning, and Validator agents for structured query processing.

* **Multi-Format Document Ingestion** – Supports PDF, DOCX, TXT, CSV, and XLSX documents through dedicated ingestion pipelines.

* **Retrieval-Augmented Generation (RAG)** – Combines semantic retrieval with Large Language Models to generate context-aware and grounded responses.

* **Semantic Search & MMR Retrieval** – Utilizes Sentence Transformers embeddings, ChromaDB vector storage, and Max Marginal Relevance (MMR) retrieval to identify relevant document content.

* **AI-Powered Question Answering** – Leverages Google Gemini 2.5 Flash to answer explanation, comparison, factual, summarization, recommendation, and creative queries.

* **Input Validation & Reliability Controls** – Uses Pydantic validation and Tenacity retry mechanisms to improve application robustness and user experience.

* **Centralized Logging & Observability** – Employs Loguru logging to track document processing, retrieval operations, agent execution, response generation, and error events.

* **Interactive Web Interface** – Streamlit-based user interface for document upload, knowledge base creation, and conversational question answering.

* **Docker Deployment** – Containerized application for simplified deployment, portability, and environment consistency.

________________________________________
## System Architecture:
 
[![System Architecture](images/architecture_diagram.png)](images/architecture_diagram.png)

## End-to-End Workflow:

[![End-to-End Workflow](images/workflow_diagram.png)](images/workflow_diagram.png)

## Multi-Agent Workflow

The application utilizes a LangGraph-based Multi-Agent architecture consisting of four specialized agents:

### Planner Agent

Detects user intent and determines the appropriate processing strategy for the query.

### Retrieval Agent

Performs semantic search using ChromaDB and MMR retrieval to identify relevant document content.

### Reasoning Agent

Generates context-aware responses using retrieved document information and Google Gemini 2.5 Flash.

### Validator Agent

Validates generated responses to improve reliability and ensure the final answer is grounded in retrieved content.

> Detailed system architecture and end-to-end workflow explained in the Project Documentation.

## Core Components

| Component | Technology | Purpose |
|------------|------------|------------|
| Programming Language | Python 3.11 | Core programming language |
| Development Environment | VS Code | Development and debugging |
| User Interface | Streamlit | Document upload and query interaction |
| Agent Workflow | LangGraph | Multi-agent orchestration |
| Embeddings | all-MiniLM-L6-v2 | Semantic representation |
| Vector Store | ChromaDB | Knowledge storage |
| Retrieval | MMR Search | Context retrieval |
| LLM | Gemini 2.5 Flash | Response generation |
| Validation | Pydantic | Input validation |
| Logging | Loguru | Observability |
| Reliability | Tenacity | Retry handling |
| Deployment | Docker | Containerization |
________________________________________

## Project Structure

The project follows a modular architecture where each component is responsible for a specific stage of the document intelligence workflow.


```text
enterprise-document-intelligence-assistant/
│
├── app/                           # Core application modules
│
│   ├── agents/                    # LangGraph multi-agent workflow
│   │   ├── agent_graph.py         # Agent orchestration workflow
│   │   ├── planner_agent.py       # Intent classification and routing
│   │   ├── retrieval_agent.py     # Semantic document retrieval
│   │   ├── reasoning_agent.py     # Response generation using LLM
│   │   └── validator_agent.py     # Response validation and quality checks
│   │
│   ├── ingestion/                 # Document ingestion layer
│   │   ├── pdf_reader.py          # PDF document reader
│   │   ├── docx_reader.py         # DOCX document reader
│   │   ├── text_reader.py         # TXT document reader
│   │   ├── csv_reader.py          # CSV document reader
│   │   └── excel_reader.py        # XLSX document reader
│   │
│   ├── preprocessing/             # Data preprocessing layer
│   │   ├── text_preprocessor.py   # Text cleaning and preparation
│   │   └── tabular_preprocessor.py# Structured data preprocessing
│   │
│   ├── rag/                       # Retrieval-Augmented Generation components
│   │   ├── chunking.py            # Document chunk generation
│   │   ├── vector_store.py        # ChromaDB vector database creation
│   │   ├── retriever.py           # MMR-based semantic retrieval
│   │   └── rag_pipeline.py        # RAG pipeline and LLM integration
│   │
│   ├── validators/                # Input validation layer
│   │   └── input_validator.py     # Query validation using Pydantic
│   │
│   └── utils/                     # Utility modules
│       └── logger.py              # Loguru logging configuration
│
├── data/                          # Sample and uploaded documents
├── .env                           # Environment variables
├── Dockerfile                     # Docker container configuration
├── requirements.txt               # Project dependencies
└── main.py                        # Streamlit application entry point
```

> Runtime artifacts such as logs and ChromaDB vector store files are generated automatically during execution and are excluded from source control.

________________________________________
## Installation

### Clone Repository

```bash
git clone https://github.com/jspdevhub/enterprise-document-intelligence-assistant.git
cd enterprise-document-intelligence-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_api_key
```

________________________________________
## Running the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## Docker Deployment

### Build Docker Image

```bash
docker build -t enterprise-document-intelligence-assistant .
```

### Run Docker Container

```bash
docker run -p 8501:8501 --env-file .env enterprise-document-intelligence-assistant
```

The application will be available at:

```text
http://localhost:8501
```

---

## Technologies Used

| Component            | Technology                               |
| -------------------- | ---------------------------------------- |
| Programming Language | Python 3.11                              |
| User Interface       | Streamlit                                |
| Agent Workflow       | LangGraph                                |
| Vector Database      | ChromaDB                                 |
| Embeddings           | Sentence Transformers (all-MiniLM-L6-v2) |
| Large Language Model | Gemini 2.5 Flash                         |
| Validation           | Pydantic                                 |
| Logging              | Loguru                                   |
| Reliability          | Tenacity                                 |
| Deployment           | Docker                                   |



