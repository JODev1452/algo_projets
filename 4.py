# PROJET : SYSTEME DE SCORE
# Consigne : Le programme demande 5 notes à l'utilisateur, les stocke dans une liste, puis calcule et affiche la moyenne de ces notes.

import statistics

def demander_notes(nb_notes=5, min_val=0.0, max_val=20.0):
    """Demande `nb_notes` notes à l'utilisateur, valide et retourne la liste de floats.

    Les notes doivent être des nombres flottants entre `min_val` et `max_val`.
    """
    notes = []
    i = 0
    while i < nb_notes:
        raw = input(f"Entrez la note {i+1} : ")
        try:
            note = float(raw)
        except ValueError:
            print("Entrée invalide — veuillez entrer un nombre (ex: 14.5).")
            continue
        if not (min_val <= note <= max_val):
            print(f"La note doit être entre {min_val} et {max_val}.")
            continue
        notes.append(note)
        i += 1
    return notes


def moyenne_notes(notes):
    """Retourne la moyenne des notes. Lance ValueError si la liste est vide."""
    if not notes:
        raise ValueError("La liste de notes est vide")
    return statistics.mean(notes)


def main():
    notes = demander_notes()
    moyenne = moyenne_notes(notes)
    print(f"La moyenne est : {moyenne:.2f}")


if __name__ == "__main__":
    main()

