from abc import ABC, abstractmethod
from .events import SaleEvent


class NotificationStrategy(ABC):
    @abstractmethod
    def send(self, sale_event: SaleEvent) -> None:
        pass
