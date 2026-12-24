class Employee:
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
employee1.affiche_nouveau_salaire()