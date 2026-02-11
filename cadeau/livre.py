from cadeau.cadeau import Cadeau

class Livre(Cadeau):
    def description(self):
        return "Livre"

    def prix(self):
        return 15.0
