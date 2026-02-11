from cadeau.cadeau import Cadeau

class DecorateurCadeau(Cadeau):
    def __init__(self, cadeau: Cadeau):
        self._cadeau = cadeau
