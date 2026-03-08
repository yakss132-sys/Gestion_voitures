class Employe:

    def __init__(self, nom, matricule):
        self.nom = nom
        self.matricule = matricule
        self.voiture = None

    def afficher_info(self):
            print("Nom:", self.nom)
            print("Matricule:", self.matricule)
            if self.voiture:
                print("Voiture:", self.voiture.modele)
            else:
                print("Aucune voiture")


class Voiture:

    def __init__(self, modele, mmatriculation):
        self.modele = modele
        self.mmatriculation = mmatriculation
        self.employe = None
    def afficher_info(self):
        print("Modele:", self.modele)
        print("mmatriculation:", self.mmatriculation)
        if self.employe:
            print("Employe:", self.employe.nom)
        else:
            print("Aucun employe")

e1 = Employe("Ali", "E01")
e2 = Employe("Sara", "E02")

v1 = Voiture("Toyota", "123ABC")
v2 = Voiture("Honda", "456XYZ")

e1.afficher_info()
e2.afficher_info()

v1.afficher_info()
v2.afficher_info()

e1.voiture = v1
v1.employe = e1

e2.voiture = v2
v2.employe = e2

e1.voiture = None
v1.employe = None

e1.voiture = v2
