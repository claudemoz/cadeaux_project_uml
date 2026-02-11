from observer.observateur import Observateur

class Lutin(Observateur):
    def actualiser(self, cadeau):
        print(f"Lutin notifié : {cadeau.description()}")
