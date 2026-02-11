from decorator.decorateur_cadeau import DecorateurCadeau

class Ruban(DecorateurCadeau):
    def description(self):
        return self._cadeau.description() + " avec ruban"

    def prix(self):
        return self._cadeau.prix() + 2
