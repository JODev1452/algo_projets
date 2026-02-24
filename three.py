# PROJET : "DEVINE LE MOT"
# Description : Un programme choissisant dans une liste de mots, un au hasard, et le joueur doit deviner ce mot en proposant des lettres. Le programme indique si la lettre proposée est dans le mot ou pas, et affiche les lettres déjà proposées.
print("")
print("Jour 2 ! Aujourd'hui, nous allons créer un projet de jeu de devinette de mot !")
print("")
nom = input("Rappelle-moi ton nom :")
print(f"Bienvenue {nom} ! Commençons alors !")
print("")

import random
# Liste des mots 
mots = ["python", "voiture", "ordinateur", "maison", "banane", "sac", "fleur", "chocolat", "soleil", "cheveux"]

essais = 5

mot_secret = random.choice(mots)
lettre = []
mot_a_deviner = ['_'] * len(mot_secret)
print("Le mot à deviner contient", len(mot_secret), "lettres.")

while essais > 0:
    # Met à jour l'affichage du mot à deviner en fonction des lettres proposées
    mot_a_deviner = [c if c in lettre else '_' for c in mot_secret]
    print("Mot à deviner :", " ".join(mot_a_deviner))

    proposition = input("Propose une lettre :").lower()
    if len(proposition) != 1 or not proposition.isalpha():
        print("Veuillez entrer une seule lettre.")
        continue
    if proposition in lettre:
        print("Vous avez déjà proposé cette lettre.")
        continue

    if proposition in mot_secret:
        print("Bien joué ! La lettre", proposition, "est dans le mot.")
        lettre.append(proposition)
    else:
        print("Non, la lettre", proposition, "n'est pas dans le mot.")
        essais -= 1
        print(f"Il te reste {essais} essais.")

    if all(l in lettre for l in mot_secret):
        print("Félicitations ! Tu as deviné le mot", mot_secret, "!")
        break
else:
    print("Désolé, tu as épuisé tous tes essais. Le mot était", mot_secret, ".")
print("")
print("Merci d'avoir joué !")
print("Au revoir !")
print("")