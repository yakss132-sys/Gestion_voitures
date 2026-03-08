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