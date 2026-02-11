from abc import ABC, abstractmethod

class Cadeau(ABC):
    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def prix(self) -> float:
        pass
