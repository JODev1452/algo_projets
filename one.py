# JEU DU NOMBRE MYSTERE
import random

def demander_nombre(prompt="Entrez un nombre : "):
    while True:
        try:
            nombre = int(input(prompt))
            if 1 <= nombre <= 100:
                return nombre
            print("Veuillez entrer un nombre entre 1 et 100.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

# L'ordinateur choisit le nombre mystère aléatoirement
nombre_mystere = random.randint(1, 100)

# Boucle de jeu 
while True:
    nombre = demander_nombre()
    if nombre < nombre_mystere:
        print("C'est plus !")
    elif nombre > nombre_mystere:
        print("C'est moins !")
    else:
        print("Bravo ! Vous avez trouvé le nombre mystère !")
        break

print("")
# FIN DU JEU
print("Merci d'avoir joué !")
print("")
