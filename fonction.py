#déclaration de la fonction
def saluer():
    print("bonjour")
saluer()

#fonction avec paramètre; une fonction peut avoir plusieurs paramètres
def saluer(nom):
    print("bonjour",nom)
saluer("moussa")

#fonction avec retour de valeur
def addition(a,b):
    return a+b
somme=addition(10,20)
print(somme)

# fonction avec paramètre par défaut, à laquelle on peut passer un argument ou pas
def saluer(nom="inconnu"):
    print("bonjour",nom)
saluer()    
saluer("moussa")