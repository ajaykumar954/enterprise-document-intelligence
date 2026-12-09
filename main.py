import os
import warnings
import logging

os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

warnings.filterwarnings("ignore")

import streamlit as st

from app.ingestion.pdf_reader import read_pdf
from app.ingestion.text_reader import read_text
from app.ingestion.csv_reader import read_csv
from app.ingestion.excel_reader import read_excel
from app.ingestion.docx_reader import read_docx


from app.rag.chunking import chunk_text
from app.rag.vector_store import create_vector_store
from app.rag.retriever import retrieve_documents

from app.agents.agent_graph import (
    build_graph
)

from pydantic import ValidationError
from app.validators.input_validator import (
    QueryInput
)

from app.utils.logger import logger

st.set_page_config(page_title="Enterprise RAG Agent")

st.set_page_config(
    page_title="Enterprise RAG Agent"
)

with st.sidebar:

    st.header("System Information")

    st.write("✦ Gemini 2.5 Flash")

    st.write("🔀 LangGraph Workflow")

    st.write("🗄️ ChromaDB Vector Store")

    st.write("🎯 MMR Retrieval")

    st.write("📋 Pydantic Validation")

    st.write("🔄 Tenacity Retry Logic")

    st.write("📝 Loguru Logging")

    st.write("🐳 Docker Deployment")

st.title("📄 Enterprise Document Intelligence Assistant")

st.caption("🧠 AI-Powered Multi-Agent RAG System using LangGraph")

st.info(
    """
    Upload enterprise documents and ask
    natural language questions.

    Supported formats:
    PDF, DOCX, TXT, CSV, XLSX
    """
)

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_files = st.file_uploader(
    "📂 Upload Documents",
    type=["pdf", "txt", "csv", "xlsx","docx"],
    accept_multiple_files=True
)

if uploaded_files:
        
    with st.spinner(
        "⏳ Processing documents and building knowledge base..."
    ):    

        all_chunks = []

        for file in uploaded_files:

            logger.info(f"Processing file: {file.name}")

            file_extension = file.name.split(".")[-1].lower()

            extracted_text = ""

            loader_map = {
                "pdf": read_pdf,
                "txt": read_text,
                "csv": read_csv,
                "xlsx": read_excel,
                "docx": read_docx
                }
            
            reader = loader_map.get(file_extension)

            if reader:
                extracted_text = reader(file)

            #st.write("### Extracted Text")

            #st.text_area(
            #    "Document content",
            #    extracted_text[:1000],
            #    height=200
            #)

            chunks = chunk_text(extracted_text)
            logger.info(
                f"{file.name}: "
                f"{len(chunks)} chunks created"
                )

            #st.write(
            #    f"### Number of chunks: {len(chunks)}"
            #) 

            all_chunks.extend(chunks)

    with st.expander("📂 Uploaded Documents"):

        for file in uploaded_files:

            st.write(
                f"📄 {file.name}"
            )   
                
    st.success(
        f"Processed {len(uploaded_files)} file(s) successfully ✅"
        )

    #st.write(
    #    f"Total chunks created: {len(all_chunks)}"
    #)

    with st.spinner("Creating embeddings and building knowledge base..."):

        vector_store = create_vector_store(
            all_chunks
        )

    logger.info(
        f"Knowledge base created "
        f"with {len(all_chunks)} chunks"
    )   

    st.success(
        "✅ Knowledge base created successfully. You can now ask questions."
    )

    with st.expander(
        "Technical Details"
    ):
        st.write(
        f"Documents Processed: {len(uploaded_files)}"
        )

        st.write(
        f"Chunks Created: {len(all_chunks)}"
        )

    st.subheader("Ask Questions")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(
                message["content"]
            )

    query = st.chat_input(
            "Ask something about your document(s)"
        )

    if query:
        
        try:

            logger.info(
            f"Question submitted: {query}"
            )

            validated_query = QueryInput(
            query=query
            )

        except ValidationError as e:

            error_message = (
                        e.errors()[0]["msg"]
                    )

            logger.warning(
                f"[VALIDATION] "
                f"Invalid Query: '{query}' | "
                f"Reason: {error_message}"
            )

            st.error(error_message)

            st.stop()

        query = validated_query.query

        st.session_state.messages.append(
            {
                "role": "user",
                "content": query
            }
        )

        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):

            thinking_placeholder = st.empty()

            thinking_placeholder.info(
                "🤖 Analyzing documents and generating response..."
            )

            if "graph" not in st.session_state:
                st.session_state.graph = build_graph()

            result = st.session_state.graph.invoke(
                {
                    "query": query,
                    "vector_store": vector_store
                }
            )

            answer = result["answer"]

            thinking_placeholder.empty()

            st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )