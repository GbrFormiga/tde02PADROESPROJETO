from .notification_strategy import NotificationStrategy
from .events import SaleEvent


class EmailStrategy(NotificationStrategy):
    def send(self, sale_event: SaleEvent) -> None:
        print(f"[E-mail] Venda realizada: {sale_event}")
