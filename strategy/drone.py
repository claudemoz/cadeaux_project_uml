from strategy.strategie_livraison import StrategieLivraison

class Drone(StrategieLivraison):
    def livrer(self, cadeau):
        print(f"Livraison par drone : {cadeau.description()}")
