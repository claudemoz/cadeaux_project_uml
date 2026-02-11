class ContexteLivraison:
    def __init__(self, strategie):
        self.strategie = strategie

    def definir_strategie(self, strategie):
        self.strategie = strategie

    def livrer(self, cadeau):
        self.strategie.livrer(cadeau)
