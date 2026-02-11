from cadeau.cadeau import Cadeau

class Jouet(Cadeau):
    def description(self):
        return "Jouet"

    def prix(self):
        return 20.0
