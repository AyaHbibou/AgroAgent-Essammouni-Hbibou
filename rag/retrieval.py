# rag/retrieval.py
# Recherche dans la base vectorielle ChromaDB

from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core import Settings
import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore

def load_index(chroma_dir: str = "./chroma_db"):
    """
    Recharge l'index depuis ChromaDB (sans réindexer)
    """
    Settings.embed_model = OllamaEmbedding(
        model_name="nomic-embed-text",
        base_url="http://localhost:11434"
    )
    Settings.llm = Ollama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",
        request_timeout=120.0
    )

    chroma_client = chromadb.PersistentClient(path=chroma_dir)
    chroma_collection = chroma_client.get_or_create_collection("agroagent")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    index = VectorStoreIndex.from_vector_store(
        vector_store,
        storage_context=storage_context
    )
    return index


def query_rag(question: str, chroma_dir: str = "./chroma_db") -> str:
    """
    Pose une question et retourne la réponse basée sur les documents
    """
    print(f"\n Question : {question}")
    index = load_index(chroma_dir)
    query_engine = index.as_query_engine(similarity_top_k=3)
    response = query_engine.query(question)
    return str(response)


