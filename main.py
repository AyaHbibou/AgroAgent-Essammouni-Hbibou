# main.py
# Point d'entrée principal d'AgroAgent

from rag.rag_pipeline import init_rag
from orchestrator.workflow import run_workflow

def main():
    print("\n🌾 Bienvenue sur AgroAgent !")
    print("Système Multi-Agents d'Aide à la Décision Agricole")
    print("(Tapez Ctrl+C pour quitter)\n")

    # Initialisation du RAG (une seule fois au démarrage)
    print(" Initialisation de la base de connaissances...")
    init_rag()

    # Boucle interactive
    while True:
        try:
            print("\n" + "="*50)
            user_input = input("🌱 Décrivez votre problème agricole :\n> ")

            if not user_input.strip():
                print("⚠️  Veuillez décrire votre problème.")
                continue

            # Lancement du workflow
            state = run_workflow(user_input)

            # Affichage du rapport final
            print("\n📋 RAPPORT FINAL :")
            print("="*50)
            print(state.get("rapport"))
            print("\n✅ Rapport sauvegardé dans le dossier outputs/")

        except KeyboardInterrupt:
            print("\n\n👋 Merci d'avoir utilisé AgroAgent. Au revoir !")
            break

if __name__ == "__main__":
    main()