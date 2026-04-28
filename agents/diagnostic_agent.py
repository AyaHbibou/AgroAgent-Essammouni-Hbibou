# agents/diagnostic_agent.py
# Agent Diagnostic : identifie la maladie ou carence via le RAG

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from rag.rag_pipeline import ask_rag

def run_diagnostic(state: dict) -> dict:
    """
    Utilise le RAG pour identifier la maladie ou carence
    à partir des symptômes extraits par l'Agent Analyste.
    """

    llm = ChatOllama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",
        timeout=120
    )

    # Recherche dans la base RAG
    query = f"Maladie ou ravageur avec ces symptômes : {state.get('symptomes')} sur culture : {state.get('culture')}"
    rag_result = ask_rag(query)

    system_prompt = """Tu es un expert en pathologie végétale.
En te basant sur les informations RAG fournies et les symptômes observés,
identifie la maladie, carence ou ravageur le plus probable.

Réponds UNIQUEMENT dans ce format :
DIAGNOSTIC: (nom de la maladie ou du ravageur)
CONFIANCE: (élevée / moyenne / faible)
EXPLICATION: (explication courte en 2-3 phrases)
"""

    context = f"""
Symptômes observés : {state.get('symptomes')}
Culture : {state.get('culture')}
Sol : {state.get('sol')}
Météo : {state.get('meteo')}

Informations issues de la base de connaissances :
{rag_result}
"""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=context)
    ]

    response = llm.invoke(messages)
    result = response.content

    # Parse la réponse
    lines = result.strip().split("\n")
    diagnostic_text = ""
    for line in lines:
        if line.startswith("DIAGNOSTIC:"):
            diagnostic_text = line.replace("DIAGNOSTIC:", "").strip()
        elif line.startswith("EXPLICATION:"):
            diagnostic_text += " — " + line.replace("EXPLICATION:", "").strip()

    state["diagnostic"] = diagnostic_text or result

    print(f" Agent Diagnostic terminé")
    print(f"   Diagnostic : {state.get('diagnostic')}")

    return state