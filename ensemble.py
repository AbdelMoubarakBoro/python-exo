#ensemble est une structure de donné qui stock des éléments avec une certaine particularité
nombres={10,20,50,10,30,40,20}
print(nombres)

#crée un ensemble vide
langages=set()
langages={"python","php","java","php"}
print(langages)

#ajout d'un élément
langages.add("go")
print(langages)

#ajout de plusieurs éléments
langages.update(["c","c++","javascript"])
print(langages)

#supprimer un élément avec remove: si l'élément n'existe pas, il y aura une erreur
langages.remove("php")
print(langages)

#supprimer un élément avec discard: si l'élément n'existe pas, il n'y aura pas d'erreur
langages.discard("php")
print(langages) 

#parcourir un ensemble
for langage in langages:
    print(langage)

#opérations mathématiques sur les ensembles
#union
groupe_a = {"Ali", "Moussa", "Abdel"}
groupe_b = {"Abdel", "Ibrahim", "Ali"}

resultat_union= groupe_a | groupe_b
print(resultat_union)

#intersection
resultat_intersection= groupe_a & groupe_b
print(resultat_intersection)

#difference
resultat_difference= groupe_a - groupe_b
print(resultat_difference)

#difference symétrique
resultat_difference_symetrique= groupe_a ^  groupe_b
print(resultat_difference_symetrique)