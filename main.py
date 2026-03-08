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

    def __init__(self, modele, immatriculation):
        self.modele = modele
        self.immatriculation = immatriculation
        self.employe = None
    def afficher_info(self):
        print("Modele:", self.modele)
        print("Immatriculation:", self.immatriculation)
        if self.employe:
            print("Employe:", self.employe.nom)
        else:
            print("Aucun employe")