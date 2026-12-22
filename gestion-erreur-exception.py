"""try:
    a = str(input("Entrez un nombre : "))
    b = str(input("Entrez un autre nombre : "))

    resultat = a + b

    print("Résultat :", resultat)

except:
    print("Une erreur est survenue.")
"""

#gérer en fonction de l'erreur
"""try:
    a = int(input("Premier nombre : "))
    b = int(input("Deuxième nombre : "))

    resultat = a / b

except ValueError:
    print("Valeur incorrecte.")

except ZeroDivisionError:
    print("Division par zéro impossible.")

else:
    print("Résultat :", resultat) 
"""
#exception avec raise exemple simple
"""age = 15

if age < 18:
    raise ValueError("Vous devez avoir au moins 18 ans.")

print("Accès autorisé.")"""

#exception avec raise pour le message d'erreur traceback ne s'affiche pas
"""try:
    a = int(input("Premier nombre : "))
    b = int(input("Deuxième nombre : "))

    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible.")

    resultat = a / b

except ValueError:
    print("Valeur incorrecte.")

except ZeroDivisionError as e:
    print(e)

else:
    print("Résultat :", resultat) 
"""

#exemple de système de connexion avec raise
def connexion(nom, mot_de_passe):

    utilisateur = "admin"
    mot_de_passe_correct = "12345"

    if  nom == "" and mot_de_passe == "":
        raise ValueError("vos identifiants sont obligatoires.")

    elif nom == "":
        raise ValueError("Le nom est obligatoire.")

    elif mot_de_passe == "":
        raise ValueError("Le mot de passe est obligatoire.")


    elif nom == utilisateur and mot_de_passe == mot_de_passe_correct:
        return "Connexion réussie"

    return "Identifiants incorrects"


try:
    resultat = connexion("df", "12345")
    print(resultat)

except ValueError as erreur:
    print("Erreur :", erreur)