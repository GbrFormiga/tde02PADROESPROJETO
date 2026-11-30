from abc import ABC, abstractmethod
from .events import SaleEvent


class Observer(ABC):
    @abstractmethod
    def update(self, event: SaleEvent) -> None:
        pass
