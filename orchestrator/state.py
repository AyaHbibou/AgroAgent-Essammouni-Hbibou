# orchestrator/state.py
# État partagé entre tous les agents AgroAgent

from typing import TypedDict, Optional

class AgroState(TypedDict):
    """
    Dictionnaire partagé entre les 4 agents.
    Chaque agent lit et écrit dans cet état.
    """

    # --- Entrée utilisateur ---
    user_input: str              # Description du problème soumis par l'agriculteur

    # --- Résultats de l'Agent Analyste ---
    culture: Optional[str]       # Type de culture (tomate, blé, maïs...)
    sol: Optional[str]           # Type de sol (argileux, sableux...)
    meteo: Optional[str]         # Conditions météo (humide, sec, chaud...)
    symptomes: Optional[str]     # Symptômes observés (taches, jaunissement...)
    type_question: Optional[str]   # MALADIE ou CONSEIL
    # --- Résultats de l'Agent Diagnostic ---
    diagnostic: Optional[str]    # Maladie ou carence identifiée

    # --- Résultats de l'Agent Conseiller ---
    recommandations: Optional[str]  # Traitements et solutions proposées

    # --- Résultats de l'Agent Rapporteur ---
    rapport: Optional[str]       # Rapport agronomique final


def init_state(user_input: str) -> AgroState:
    """
    Initialise l'état avec la description du problème.
    Toutes les autres valeurs sont vides au départ.
    """
    return AgroState(
        user_input=user_input,
        culture=None,
        sol=None,
        meteo=None,
        symptomes=None,
        diagnostic=None,
        recommandations=None,
        rapport=None,
        type_question=None,
    )