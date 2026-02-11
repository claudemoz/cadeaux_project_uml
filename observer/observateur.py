from abc import ABC, abstractmethod
from cadeau.cadeau import Cadeau

class Observateur(ABC):
    @abstractmethod
    def actualiser(self, cadeau: Cadeau):
        pass
