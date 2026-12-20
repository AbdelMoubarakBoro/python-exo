#conditin
age =20
if age  >= 18:
    print('majeur')
else:
    print('pas')

note=13
if note >= 16:
    print("tres bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("assez bien")
else:
    print("passable")

#boucle
langages=["python","html","java"]
for langage in langages:
    print(langage)

# range génère une séquence de nombre
for i in range(1,6):
    print(i)

compteur =1
while compteur  <= 5:
    print(compteur)
    compteur +=1