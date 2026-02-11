from strategy.strategie_livraison import StrategieLivraison

class Rennes(StrategieLivraison):
    def livrer(self, cadeau):
        print(f"Livraison par rennes : {cadeau.description()}")
