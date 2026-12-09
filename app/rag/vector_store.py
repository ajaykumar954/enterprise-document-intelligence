from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from sentence_transformers import SentenceTransformer


class LocalEmbeddingModel(Embeddings):

    def __init__(self):
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def embed_documents(self, texts):
        return self.model.encode(
            texts
        ).tolist()

    def embed_query(self, text):
        return self.model.encode(
            text
        ).tolist()


def create_vector_store(chunks):

    documents = [
        Document(page_content=chunk)
        for chunk in chunks
    ]

    embedding_model = LocalEmbeddingModel()

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name="enterprise_docs"
    )

    return vector_store