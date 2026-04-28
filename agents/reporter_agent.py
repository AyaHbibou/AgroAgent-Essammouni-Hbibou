# agents/reporter_agent.py
# Agent Rapporteur : génère le rapport agronomique final

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from datetime import datetime
import os

def run_reporter(state: dict) -> dict:
    """
    Compile toutes les informations des agents précédents
    et génère un rapport agronomique structuré.
    """

    llm = ChatOllama(
        model="llama3.2:1b",
        base_url="http://localhost:11434",
        timeout=120
    )

    system_prompt = """Tu es un expert agronome. Rédige un rapport agricole professionnel en français.
Écris chaque section UNE SEULE FOIS. Ne répète aucune section."""

    context = f"""Rédige un rapport agronomique avec ces sections (chacune UNE SEULE FOIS) :

1. RÉSUMÉ EXÉCUTIF
2. ANALYSE DE LA SITUATION
3. DIAGNOSTIC
4. RECOMMANDATIONS ET TRAITEMENTS
5. CALENDRIER D'ACTION
6. CONCLUSION

Données :
- Culture : {state.get('culture')}
- Sol : {state.get('sol')}
- Météo : {state.get('meteo')}
- Symptômes : {state.get('symptomes')}
- Diagnostic : {state.get('diagnostic')}
- Recommandations : {state.get('recommandations')}"""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=context)
    ]

    response = llm.invoke(messages)
    rapport = response.content

    state["rapport"] = rapport

    # Sauvegarde du rapport dans outputs/
    os.makedirs("./outputs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = f"./outputs/rapport_{timestamp}.txt"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(rapport)

    print(f"Agent Rapporteur terminé")
    print(f"   Rapport sauvegardé : {filepath}")

    return state