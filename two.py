
print("")
print("Bienvenue dans ton apprentissage de Python avec l'algorithme !")
print("")
nom = input("Comment t'appelles-tu ? ")
print(f"Enchanté, {nom} ! Commençons alors !")


# EXERCICE DU NOMBRE PREMIER

import math

def est_premier(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
# Demandez à l'utilisateur d'entrer un nombre
nombre = int(input("Entrez un nombre : "))
if est_premier(nombre):
    print(f"{nombre} est un nombre premier.")
else:
    print(f"{nombre} n'est pas un nombre premier.")

# Fin du programme 


print("")


# DEFI DU PALINDROME
def est_palindrome(mot):
    mot = mot.lower()
    mot_inverse = mot[::-1]

    if mot == mot_inverse:
        return True
    else:
        return False
# Demandez à l'utilisateur d'entrer un mot
mot = input(f"{nom}, entre un mot : ")
if est_palindrome(mot):
    print(f"{mot} est un palindrome.")
else:
    print(f"{mot} n'est pas un palindrome.")

# Fin du programme

print("")
print("")
print(f"Merci beaucoup {nom}, tu as fait du bon travail !")
print("")

# The END!!!

