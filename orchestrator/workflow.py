# orchestrator/workflow.py
# Chef d'orchestre : appelle les 4 agents dans l'ordre

from orchestrator.state import init_state
from agents.analyst_agent import run_analyst
from agents.diagnostic_agent import run_diagnostic
from agents.advisor_agent import run_advisor
from agents.reporter_agent import run_reporter

def run_workflow(user_input: str) -> dict:
    """
    Lance le flux complet des 4 agents :
    Analyste → Diagnostic → Conseiller → Rapporteur
    """

    print("\n" + "="*50)
    print("🌾 AGROAGENT - Démarrage du workflow")
    print("="*50)

    # Initialisation de l'état
    state = init_state(user_input)

    # Agent 1 : Analyste
    print("\n [1/4] Agent Analyste...")
    state = run_analyst(state)

    # Agent 2 : Diagnostic
    print("\n [2/4] Agent Diagnostic...")
    state = run_diagnostic(state)

    # Agent 3 : Conseiller
    print("\n [3/4] Agent Conseiller...")
    state = run_advisor(state)

    # Agent 4 : Rapporteur
    print("\n [4/4] Agent Rapporteur...")
    state = run_reporter(state)

    print("\n" + "="*50)
    print(" AGROAGENT - Workflow terminé !")
    print("="*50)

    return state