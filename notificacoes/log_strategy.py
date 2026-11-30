from .notification_strategy import NotificationStrategy
from .events import SaleEvent


class LogStrategy(NotificationStrategy):
    def send(self, sale_event: SaleEvent) -> None:
        print(f"[Log] Venda registrada: {sale_event}")
