from .events import SaleEvent
from .notification_strategy import NotificationStrategy
from .observer import Observer


class NotificationObserver(Observer):
    def __init__(self, strategy: NotificationStrategy) -> None:
        self._strategy = strategy

    def update(self, event: SaleEvent) -> None:
        self._strategy.send(event)
