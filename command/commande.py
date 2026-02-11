from abc import ABC, abstractmethod

class Commande(ABC):
    @abstractmethod
    def executer(self):
        pass
