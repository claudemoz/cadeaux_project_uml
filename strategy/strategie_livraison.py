from abc import ABC, abstractmethod
from cadeau.cadeau import Cadeau

class StrategieLivraison(ABC):
    @abstractmethod
    def livrer(self, cadeau: Cadeau):
        pass
