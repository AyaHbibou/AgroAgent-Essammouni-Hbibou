# agents/analyst_agent.py
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

def run_analyst(state: dict) -> dict:

    llm = ChatOllama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",
        timeout=120
    )

    prompt = f"""Analyse ce message agricole et réponds EXACTEMENT dans ce format :

CULTURE: [la plante concernée, ou "non précisé"]
SOL: [type de sol ou "non précisé"]
METEO: [conditions météo ou "non précisé"]
SYMPTOMES: [les symptômes observés, ou "aucun symptôme — question générale"]
TYPE: [MALADIE si c'est un problème de maladie/ravageur, ou CONSEIL si c'est une question générale]

Message : {state["user_input"]}"""

    response = llm.invoke([HumanMessage(content=prompt)])
    result = response.content

    for line in result.strip().split("\n"):
        line = line.strip()
        if line.startswith("CULTURE:"):
            state["culture"] = line.replace("CULTURE:", "").strip()
        elif line.startswith("SOL:"):
            state["sol"] = line.replace("SOL:", "").strip()
        elif line.startswith("METEO:"):
            state["meteo"] = line.replace("METEO:", "").strip()
        elif line.startswith("SYMPTOMES:"):
            state["symptomes"] = line.replace("SYMPTOMES:", "").strip()
        elif line.startswith("TYPE:"):
            state["type_question"] = line.replace("TYPE:", "").strip()

    # Fallback intelligent
    if not state.get("culture") or state.get("culture") == "non précisé":
        # Détection basique de la culture dans le texte
        texte = state["user_input"].lower()
        if "poivr" in texte:
            state["culture"] = "poivron"
        elif "tomat" in texte:
            state["culture"] = "tomate"
        elif "blé" in texte or "ble" in texte:
            state["culture"] = "blé"
        else:
            state["culture"] = "culture non précisée"

    if not state.get("symptomes"):
        state["symptomes"] = state["user_input"]
    if not state.get("sol"):
        state["sol"] = "non précisé"
    if not state.get("meteo"):
        state["meteo"] = "non précisé"
    if not state.get("type_question"):
        state["type_question"] = "CONSEIL"

    print(f"✅ Agent Analyste terminé")
    print(f"   Culture   : {state.get('culture')}")
    print(f"   Sol       : {state.get('sol')}")
    print(f"   Météo     : {state.get('meteo')}")
    print(f"   Symptômes : {state.get('symptomes')}")
    print(f"   Type      : {state.get('type_question')}")

    return state