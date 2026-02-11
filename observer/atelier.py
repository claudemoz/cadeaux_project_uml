from observer.observateur import Observateur

class Atelier:
    def __init__(self):
        self.observateurs = []

    def ajouter_observateur(self, obs: Observateur):
        self.observateurs.append(obs)

    def notifier(self, cadeau):
        for obs in self.observateurs:
            obs.actualiser(cadeau)

    def creer_cadeau(self, fabrique):
        cadeau = fabrique.creer_cadeau()
        self.notifier(cadeau)
        return cadeau
