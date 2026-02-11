from decorator.decorateur_cadeau import DecorateurCadeau

class Message(DecorateurCadeau):
    def description(self):
        return self._cadeau.description() + " avec message"

    def prix(self):
        return self._cadeau.prix() + 3
