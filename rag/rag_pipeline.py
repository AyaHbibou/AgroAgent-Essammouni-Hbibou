# rag/rag_pipeline.py
# Pipeline RAG complet : ingestion + indexation + requête


from rag.ingestion import load_documents
from rag.indexing import build_index
from rag.retrieval import query_rag
import os

def init_rag(data_dir: str = "./data", chroma_dir: str = "./chroma_db"):
    """
    Initialise le RAG : charge les documents et crée l'index.
    À appeler une seule fois au démarrage.
    """
    # Si la base existe déjà, on ne réindexe pas
    if os.path.exists(chroma_dir) and os.listdir(chroma_dir):
        print(" Base vectorielle déjà existante, chargement direct.")
        return

    print("Initialisation du RAG...")
    docs = load_documents(data_dir)
    build_index(docs, chroma_dir)
    print("RAG initialisé avec succès !")


def ask_rag(question: str, chroma_dir: str = "./chroma_db") -> str:
    """
    Pose une question au RAG et retourne la réponse.
    """
    return query_rag(question, chroma_dir)


