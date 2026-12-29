"""class Employee:
    def __init__(self,nom,poste,salaire):
        self.nom=nom
        self.poste=poste
        self.salaire=salaire
    
    def affiche_info(self):
        print("Nom:",self.nom)
        print("Poste:",self.poste)
        print("Salaire:",self.salaire)

    def augmenter_salaire(self,montant):
        self.salaire += montant

    def affiche_nouveau_salaire(self):
        print("le nouveau salaire:",self.salaire)
    
employee1=Employee("Moussa","Développeur",150000)
employee1.affiche_info()
employee1.augmenter_salaire(25000)
employee1.affiche_nouveau_salaire()"""

#encapsulation consiste à protéger les données d'une classe en les rendant privées et en fournissant des méthodes pour y accéder et les modifier. Cela permet de contrôler l'accès aux attributs et de garantir l'intégrité des données.
#en python on utise (_) pour proteger les données d'une classe et ses sous classes. et (__) pour proteger les données l'acces direct de l'attribut
# on utilise les méthodes getter et setter pour accéder et modifier les attributs privés d'une classe. Les getters permettent de récupérer la valeur d'un attribut privé, tandis que les setters permettent de modifier cette valeur de manière contrôlée.
"""class Employee:
    def __init__(self,nom,salaire):
        self.nom=nom
        self.__salaire=salaire
    
    def get_salaire(self):
        return self.__salaire

    def set_salaire(self,nouveau_salaire):
        if nouveau_salaire > 0:
            self.__salaire = nouveau_salaire
        else:
            print("Le salaire doit être supérieur à zéro.")

employee1=Employee("Moussa",150000)
print("Nom:",employee1.nom)
print("Salaire:",employee1.get_salaire())
employee1.set_salaire(200000)
print("Nouveau salaire:",employee1.get_salaire())"""

#compte bancaire
"""class CompteBancaire:
    def __init__(self,titulaire ,solde):
        self.titulaire=titulaire
        self.__solde=solde
    
    def solde(self):
        return self.__solde

    def deposer(self,montant):
        if montant > 0:
            self.__solde += montant
            print(f"Vous avez déposé {montant}. Nouveau solde: {self.__solde}")
        else:
            print("Le montant du dépôt doit être supérieur à zéro.")
    
    def retirer(self,montant):
        if montant > 0 and montant <= self.__solde:
            self.__solde -= montant
            print(f"Vous avez retiré {montant}. Nouveau solde: {self.__solde}")
        else:
            print("Le montant du retrait est invalide ou dépasse le solde disponible.")

titulaire1=CompteBancaire("Moussa",1000)
print("Titulaire:",titulaire1.titulaire)
print("Solde initial:",titulaire1.solde())
titulaire1.deposer(500)
titulaire1.retirer(300) 
print("solde:",titulaire1.solde())"""

#Heritage est un mécanisme qui permet à une classe (classe dérivée ou sous-classe) d'hériter des attributs et des méthodes d'une autre classe (classe de base ou super-classe). Cela favorise la réutilisation du code et la création de hiérarchies de classes.
"""class Employee:
    def __init__(self,nom,age,ancienete,salaire):
        self.nom=nom
        self.age=age
        self.ancienete=ancienete
        self.salaire=salaire

    def affiche_info(self):
        print("Nom:",self.nom)
        print("Age:",self.age)
        print("Ancieneté:",self.ancienete)
        print("Salaire:",self.salaire)

class Developer(Employee):
    def __init__(self,nom,age,ancienete,salaire,langage):
        super().__init__(nom,age,ancienete,salaire)
        self.langage=langage

    def affiche_langage(self):
        print("Langage:",self.langage)

employee1=Developer("Moussa",30,5,150000,"Python")
employee1.affiche_info()
employee1.affiche_langage()"""

#réécriture de méthode (method overriding) est un mécanisme qui permet à une sous-classe de fournir une implémentation spécifique d'une méthode qui est déjà définie dans sa super-classe. Cela permet à la sous-classe de modifier le comportement hérité de la super-classe.
"""class Utilisateur:
    def __init__(self,nom):
        self.nom=nom

    def affiche_role(self):
        print("Je suis un utilisateur.")
    
class Eleve(Utilisateur):
    def affiche_role(self):
        print("Je suis un élève.")
        super().affiche_role()

utilisateur=Utilisateur("Moussa")
utilisateur.affiche_role()
eleve=Eleve("Ali")
eleve.affiche_role()"""

#polymorphisme est un concept de la programmation orientée objet qui permet à des objets de différentes classes d'être traités de manière uniforme, en utilisant une interface commune. Cela permet d'utiliser des méthodes avec le même nom mais des comportements différents selon la classe de l'objet.
#gestion de paiments

"""class Paiement:
    def effectuer_paiement(self):
        print("Paiement en cours")

class OrangeMoney(Paiement):
    def effectuer_paiement(self):
        print("Paiement effectué avec OrangeMoney")

class MoovMoney:
    def effectuer_paiement(self):
        print("Paiement effectué avec Moov Money")

class CarteBancaire(Paiement):
    def effectuer_paiement(self):
        print("Paiement effectué avec CarteBancaire")

paiements=[OrangeMoney(),MoovMoney(),CarteBancaire()]
for paiement in paiements:
    paiement.effectuer_paiement()"""

#abstraction est un concept de la programmation orientée objet qui consiste à représenter les caractéristiques essentielles d'un objet tout en masquant les détails d'implémentation. Cela permet de se concentrer sur ce qu'un objet fait plutôt que sur la manière dont il le fait.
"""from abc import ABC,abstractmethod
class Notification(ABC):
    def __init__(self,message):
            self.message=message

    @abstractmethod
    def envoyer_notification(self,message):
        pass
        

class EmailNotification(Notification):
    def envoyer_notification(self):
        print(f"Notification par email:{self.message}")

class SMSNotification(Notification):
    def envoyer_notification(self):
        print(f"Notification par SMS:{self.message}")

email=EmailNotification("email@exemple.com")
sms=SMSNotification("1234567890")
email.envoyer_notification()
sms.envoyer_notification()

#for notification in [EmailNotification("Bonjour!"),SMSNotification("Salut!")]:
#    notification.envoyer_notification()"""

"""from abc import ABC, abstractmethod

class Paiement(ABC):

    @abstractmethod
    def effectuer_paiement(self, montant):
        pass


class OrangeMoney(Paiement):

    def effectuer_paiement(self, montant):
        print("Paiement de", montant, "FCFA effectué avec Orange Money")


class CarteBancaire(Paiement):

    def effectuer_paiement(self, montant):
        print("Paiement de", montant, "FCFA effectué par carte bancaire")"""


#methode de class et methode statique
#methode de classe
"""class Employe:

    entreprise = "Digikina"

    def __init__(self, nom):
        self.nom = nom

    @classmethod
    def afficher_entreprise(cls):
        print("Entreprise :", cls.entreprise)


Employe.afficher_entreprise()"""

#Une méthode statique est une méthode qui appartient à la classe, mais qui n'a pas besoin d'accéder aux attributs de l'objet ou de la classe
"""class Calcul:

    @staticmethod
    def additionner(a, b):
        return a + b


resultat = Calcul.additionner(10, 20)

print(resultat)"""

#la composition:un objet utilise un autre objet comme composant
#je cré deux classes et l'une des classes stock l'autre dans un de ses attributs
"""class Moteur:
    def demarrer(self):
        print("Le moteur démarre.")


class voiture:
    def __init__(self,marque):
        self.marque=marque
        self.moteur = Moteur()

    def demarrer_voiture(self):
        print(f"La voiture {self.marque} démarre.")
        self.moteur.demarrer()

voiture1=voiture("Toyota")
voiture1.demarrer_voiture()"""

#exemple de composition avec arguments
"""class Adresse:
    def __init__(self, ville, quartier):
        self.ville = ville
        self.quartier = quartier


class Eleve:
    def __init__(self, nom, ville, quartier):
        self.nom = nom
        self.adresse = Adresse(ville, quartier)


eleve1 = Eleve("Moussa", "Ouagadougou", "Dassasgho")

print(eleve1.adresse.ville)
print(eleve1.adresse.quartier)"""

#agregation utilise des objets indépendamment d'elle, ou regroupe des objets qui peuvent exister indépendamment de la classe qui les contient. 
"""class Enseignant:
    def __init__(self,nom):
        self.nom=nom
    
    def afficher(self):
        print("Enseignant:",self.nom)

class Ecole:
    def __init__(self,nom,enseignants):
        self.nom=nom
        self.enseignants=enseignants
    def afficher_enseignants(self):
        print("Ecole:",self.nom)
        for enseignant in self.enseignants:
            enseignant.afficher()


enseignant1=Enseignant("Moussa")
enseignant2=Enseignant("Ali")
liste_enseignants=[enseignant1,enseignant2]
ecole=Ecole("Lycée",liste_enseignants)
ecole.afficher_enseignants()"""

#Héritage multiple
"""class A:
    def afficher(self):
        print("Classe A")


class B:
    def afficher(self):
        print("Classe B")


class C(A, B):
    pass


objet = C()

objet.afficher()  # Classe A
B.afficher(objet) # Classe B"""

#les propriétés permettent d'acceder à une methode comme si c'était un attribut(sans parenthèses)
"""class Employe:

    def __init__(self, nom, salaire):
        self.nom = nom
        self.__salaire = salaire

    @property
    def salaire(self):
        return self.__salaire

employe1 = Employe("Moussa", 150000)

print(employe1.salaire)"""

#modification d'une propriété avec un setter
"""class Employe:

    def __init__(self, nom, salaire):
        self.nom = nom
        self.__salaire = salaire

    # Getter : lire le salair
    @property
    def salaire(self):
        return self.__salaire

      # Setter : modifier le salaire
    @salaire.setter
    def salaire(self, nouveau_salaire):
        if nouveau_salaire > 0:
            self.__salaire = nouveau_salaire
        else:
            print("Le salaire doit être supérieur à zéro.")"""


#exo gestion scolaire
class Personne:
    def __init__(self,nom,prenom,age):
        self.nom=nom
        self.prenom=prenom
        self.age=age
    
    def affiche_infos(self):
        print("Nom:",self.nom)
        print("Prénom:",self.prenom)
        print("Age:",self.age)

class Eleve(Personne):
    def __init__(self,nom,prenom,age,matricule,classe,moyenne):
        super().__init__(nom,prenom,age)
        self.matricule=matricule
        self.classe=classe
        self.__moyenne=moyenne

    @property
    def moyenne(self):
        return self.__moyenne

    @moyenne.setter
    def moyenne(self,nouvelle_moyenne):
        if (nouvelle_moyenne <0 or nouvelle_moyenne >20):
            raise ValueError("la moyenne doit etre supérieur à 0 et inférieur ou égal à 20")
        else:
            self.__moyenne=nouvelle_moyenne

    def affiche_infos(self):
        super().affiche_infos()
        print("Matricule:",self.matricule)
        print("classe:",self.classe)

class Enseignant(Personne):
    def __init__(self,nom,prenom,age,specialite,salaire):
        super().__init__(nom,prenom,age)
        self.specialite=specialite
        self.salaire=salaire

    def affiche_infos(self):
        super().affiche_infos()
        print("Spécialité:",self.specialite)
        print("Salaire:",self.salaire)


enseignant=Enseignant("TRAORE","Mamadou",32,"Mathématique",150000)
eleve=Eleve("TRAORE","Moussa",16,"EL001","3",15)
enseignant.affiche_infos()
eleve.affiche_infos()
print(eleve.moyenne)
eleve.moyenne=17
print(eleve.moyenne)

