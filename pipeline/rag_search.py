import chromadb
from chromadb.config import Settings
from langchain_community.vectorstores import Chroma
from pipeline.embedding import get_embedding
from config import CHROMA_DIR

def get_vector_db():
    client = chromadb.Client(
        Settings(
            persist_directory=CHROMA_DIR,
            anonymized_telemetry=False
        )
    )

    return Chroma(
        client=client,
        collection_name="diary_collection",
        embedding_function=get_embedding()
    )


def search_diary_via_chroma(query: str, k: int = 5):
    db = get_vector_db()

    docs = db.similarity_search(query, k=k)

    return [
        {
            "text": d.page_content,
            "metadata": d.metadata
        }
        for d in docs
    ]
