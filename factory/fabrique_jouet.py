from factory.fabrique_cadeau import FabriqueCadeau
from cadeau.jouet import Jouet

class FabriqueJouet(FabriqueCadeau):
    def creer_cadeau(self):
        return Jouet()
