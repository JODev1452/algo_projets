# PROJET : MINI GESTIONNAIRE DE BUDGET (CONSOLE)

# Consigne : Le programme permet à l'utilisateur de gérer un budget mensuel. Il doit pouvoir ajouter des dépenses, afficher le total des dépenses, et afficher le solde restant par rapport à un budget initial.
from decimal import Decimal, InvalidOperation, getcontext
import json
from pathlib import Path

getcontext().prec = 28


def demander_budget_initial():
    """Demande et retourne le budget initial en Decimal (>= 0)."""
    while True:
        raw = input("Entrez votre budget mensuel initial : ")
        try:
            budget = Decimal(raw)
            if budget < 0:
                print("Le budget ne peut pas être négatif.")
                continue
            return budget
        except (InvalidOperation, ValueError):
            print("Entrée invalide — veuillez entrer un nombre (ex: 1500.00).")


def ajouter_depense(expenses, description, montant):
    """Ajoute une dépense à la liste `expenses`. `montant` est un Decimal."""
    expenses.append({"description": description, "amount": str(montant)})


def total_depenses(expenses):
    """Retourne la somme (Decimal) des montants dans `expenses`."""
    total = Decimal('0')
    for e in expenses:
        total += Decimal(e["amount"])
    return total


def afficher_depenses(expenses):
    if not expenses:
        print("Aucune dépense enregistrée.")
        return
    print("Liste des dépenses :")
    for i, e in enumerate(expenses, 1):
        amt = Decimal(e["amount"]).quantize(Decimal('0.01'))
        print(f"{i}. {e['description']} — {amt} €")


def afficher_solde(budget, expenses):
    dep = total_depenses(expenses)
    solde = budget - dep
    print(f"Budget initial : {budget:.2f} €")
    print(f"Total dépenses : {dep:.2f} €")
    print(f"Solde restant : {solde:.2f} €")


def save_expenses(path: str, expenses):
    p = Path(path)
    p.write_text(json.dumps(expenses, ensure_ascii=False, indent=2))
    print(f"Dépenses sauvegardées dans {path}")


def load_expenses(path: str):
    p = Path(path)
    if not p.exists():
        return []
    data = json.loads(p.read_text())
    # Ensure amounts are strings representing decimals
    for e in data:
        e["amount"] = str(Decimal(e["amount"]))
    return data


def main():
    print("")
    print("Mini gestionnaire de budget — console")
    print("")
    budget = demander_budget_initial()
    expenses = []
    autosave = "expenses.json"

    while True:
        print("")
        print("1) Ajouter une dépense")
        print("2) Lister les dépenses")
        print("3) Total des dépenses")
        print("4) Afficher solde")
        print("5) Charger dépenses (expenses.json)")
        print("6) Sauvegarder dépenses (expenses.json)")
        print("7) Quitter")
        choice = input("Choix : ")
        if choice == '1':
            desc = input("Description : ")
            raw = input("Montant (ex: 12.50) : ")
            try:
                amt = Decimal(raw)
                if amt < 0:
                    print("Le montant ne peut pas être négatif.")
                    continue
            except (InvalidOperation, ValueError):
                print("Montant invalide.")
                continue
            ajouter_depense(expenses, desc, amt)
            print("Dépense ajoutée.")
        elif choice == '2':
            afficher_depenses(expenses)
        elif choice == '3':
            print(f"Total dépenses : {total_depenses(expenses):.2f} €")
        elif choice == '4':
            afficher_solde(budget, expenses)
        elif choice == '5':
            expenses = load_expenses(autosave)
            print("Dépenses chargées.")
        elif choice == '6':
            save_expenses(autosave, expenses)
        elif choice == '7':
            confirm = input("Voulez-vous sauvegarder avant de quitter ? (o/N) : ")
            if confirm.lower() == 'o':
                save_expenses(autosave, expenses)
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Veuillez entrer un nombre entre 1 et 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterruption — au revoir !")

