from facade.facade_cadeau import FacadeCadeau
from factory.fabrique_jouet import FabriqueJouet
from strategy.drone import Drone

if __name__ == "__main__":
    facade = FacadeCadeau()
    facade.commander_cadeau(FabriqueJouet(), Drone())
