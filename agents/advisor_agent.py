# agents/advisor_agent.py
# Agent Conseiller : propose des solutions et traitements via le RAG

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from rag.rag_pipeline import ask_rag

def run_advisor(state: dict) -> dict:
    """
    Utilise le RAG pour proposer des solutions concrètes
    basées sur le diagnostic de l'Agent Diagnostic.
    """

    llm = ChatOllama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",
        timeout=120
    )

    # Recherche dans la base RAG
    query = f"Traitements et solutions pour : {state.get('diagnostic')} sur culture : {state.get('culture')}"
    rag_result = ask_rag(query)

    system_prompt = """Tu es un conseiller agricole expert.
En te basant sur le diagnostic et les informations de la base de connaissances,
propose des recommandations concrètes et pratiques.

Réponds UNIQUEMENT dans ce format :
TRAITEMENT_IMMEDIAT: (action à faire immédiatement)
TRAITEMENT_PREVENTIF: (mesures préventives pour l'avenir)
PRODUITS: (produits ou substances recommandés)
CALENDRIER: (quand appliquer les traitements)
"""

    context = f"""
Diagnostic : {state.get('diagnostic')}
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

    state["recommandations"] = result

    print(f" Agent Conseiller terminé")
    print(f"   Recommandations : {state.get('recommandations')[:100]}...")

    return state