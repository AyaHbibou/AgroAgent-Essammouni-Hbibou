# rag/indexing.py
# Découpage en chunks, génération embeddings, stockage ChromaDB

from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.core import Settings
import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore

def build_index(documents: list, chroma_dir: str = "./chroma_db"):
    """
    - Découpe les documents en chunks
    - Génère les embeddings avec nomic-embed-text
    - Stocke dans ChromaDB
    """

    print("\n  Configuration des embeddings...")
    Settings.embed_model = OllamaEmbedding(
        model_name="nomic-embed-text",
        base_url="http://localhost:11434"
    )

    # Pas besoin de LLM pour l'indexation
    Settings.llm = None

    print("  Découpage des documents en chunks...")
    splitter = SentenceSplitter(
        chunk_size=512,
        chunk_overlap=50
    )

    print(" Connexion à ChromaDB...")
    chroma_client = chromadb.PersistentClient(path=chroma_dir)
    chroma_collection = chroma_client.get_or_create_collection("agroagent")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    print(" Indexation en cours...")
    index = VectorStoreIndex.from_documents(
        documents,
        storage_context=storage_context,
        transformations=[splitter],
        show_progress=True
    )

    print(" Indexation terminée ! Base vectorielle sauvegardée dans chroma_db/")
    return index


