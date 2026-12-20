#stock les infos sous formes de paire et de cles
etudiant={
    "nom":"abdel",
    "age":26,
    "filière":"informatique",
    "annee":2026
}

#acceder aux valeurs a travers les clés
print(etudiant["nom"])

#ajouter une valeur
etudiant["téléphone"]="74767502"
print(etudiant)

#modifier
etudiant["age"]=27
print(etudiant)

#supprimer une info
etudiant.pop("annee")
print(etudiant)

univer=etudiant
print(univer)

#vider un dictionnaire
etudiant.clear()
print(univer)

#parcourir un dictionnaire a partir de la clé
formation={
    "nom":"html",
    "duree":"2 week",
    "prix":"15000"
}

for cle in formation:
    print(cle)

#parcourir a paritir de la valeur
for valeur in formation.values():
    print(valeur)

#parcourir a affichant le tout
for cle,valeur in formation.items():
    print(cle,":",valeur)

formation.update({
    "disponibe":"oui",
    "lieu":"ouaga"
})
print(formation)

#dictionnaire imbriquée
formations={
    "formation1":{
        "nom":"python",
        "prix":"14700",
        "durée":"3 week"
    },
    "formation2":{
        "nom":"java",
        "duree":"3 week",
        "prix":"20000",
        "disponible":"oui"
    }
}
print(formations["formation1"]["nom"])
formations["formation2"].pop("disponible")
print(formations["formation2"])