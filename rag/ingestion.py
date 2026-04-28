# rag/ingestion.py
# Chargement des documents depuis le dossier data/

from llama_index.core import SimpleDirectoryReader

def load_documents(data_dir: str = "./data") -> list:
    """
    Charge tous les PDFs depuis le dossier data/
    """
    print(f"📂 Chargement des documents depuis : {data_dir}")

    reader = SimpleDirectoryReader(
        input_dir=data_dir,
        recursive=False,
        required_exts=[".pdf"]
    )

    docs = reader.load_data()
    
    noms = set(d.metadata.get('file_name') for d in docs)
    print(f"✅ {len(docs)} page(s) chargée(s) depuis {len(noms)} fichier(s)")
    for nom in noms:
        print(f"   📄 {nom}")

    return docs


