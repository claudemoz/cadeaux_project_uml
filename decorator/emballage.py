from decorator.decorateur_cadeau import DecorateurCadeau

class Emballage(DecorateurCadeau):
    def description(self):
        return self._cadeau.description() + " avec emballage"

    def prix(self):
        return self._cadeau.prix() + 5
