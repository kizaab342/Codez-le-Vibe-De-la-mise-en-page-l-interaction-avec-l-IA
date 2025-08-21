# Début du programme

# Initialisation des compteurs
longueur = 0
nombre_mots = 0
nombre_voyelles = 0
phrase = ''

print("Veuillez saisir une phrase se terminant par un point :")

# Lire la phrase caractère par caractère
while True:
    caractere = input("Tapez un caractère : ")
    if len(caractere) != 1:
        print("Veuillez saisir un seul caractère à la fois.")
        continue
    
    phrase += caractere
    longueur += 1

    # Vérifier si c'est une voyelle
    if caractere.lower() in 'aeiou':
        nombre_voyelles += 1

    # Arrêter la boucle si c'est le point final
    if caractere == '.':
        break

# Compter le nombre de mots (les mots sont séparés par un espace)
nombre_mots = phrase.count(' ') + 1  # au moins un mot

# Afficher les résultats
print("\nRésultats :")
print("Longueur de la phrase :", longueur)
print("Nombre de mots :", nombre_mots)
print("Nombre de voyelles :", nombre_voyelles)