from app.portefeuille import Portefeuille

def main():
    utilisateur = input("👤 Entrez votre nom : ")
    wallet = Portefeuille(utilisateur)

    while True:
        print("\n--- MENU ---")
        print("1. Afficher le solde")
        print("2. Déposer de l'argent")
        print("3. Retirer de l'argent")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            wallet.afficher_solde()
        elif choix == "2":
            montant = float(input("Montant à déposer : "))
            wallet.depot(montant)
        elif choix == "3":
            montant = float(input("Montant à retirer : "))
            wallet.retrait(montant)
        elif choix == "4":
            print("👋 Au revoir !")
            break
        else:
            print("❌ Choix invalide.")

if __name__ == "__main__":
    main()
def main():
    print("Bienvenue dans Portefeuille Virtuel 💰")

if __name__ == "__main__":
    main()
