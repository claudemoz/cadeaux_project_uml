from abc import ABC, abstractmethod
from cadeau.cadeau import Cadeau

class FabriqueCadeau(ABC):
    @abstractmethod
    def creer_cadeau(self) -> Cadeau:
        pass
