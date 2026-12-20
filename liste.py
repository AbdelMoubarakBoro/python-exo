noms=["abdel","aziz","ousmane","ali"]
age=[25,20,18,15]
note=[20,14,10,8]

print(noms)
print(noms[1])

# ajout d'un élément à la fin de la liste
noms.append("moussa")
print(noms)

#ajout d'un élément à une position précise
noms.insert(2,"moubarak")
print(noms)

#supprime un élément à partir de sa valeur
noms.remove("ousmane")
print(noms)

#supprimer un élément à partir de son indice
noms.pop(4)
print(noms)

#supprime un élément ou la liste entière
del noms[1]
print(noms)

print(note)
del note

for i in range(len(noms)):
    print(noms[i])

#tuple: un tuple est non modifiable
#si l'on veut ajouter ou supprimer on le converti en liste avec list() et reconvertir avec tuple()
coordonnées=(-452.32,-875.24)
coordonnées=-478.252,-85.32
