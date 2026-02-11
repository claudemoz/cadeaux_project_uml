from strategy.strategie_livraison import StrategieLivraison

class Traineau(StrategieLivraison):
    def livrer(self, cadeau):
        print(f"Livraison par traîneau : {cadeau.description()}")
