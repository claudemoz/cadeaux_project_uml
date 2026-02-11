from factory.fabrique_cadeau import FabriqueCadeau
from cadeau.livre import Livre

class FabriqueLivre(FabriqueCadeau):
    def creer_cadeau(self):
        return Livre()
