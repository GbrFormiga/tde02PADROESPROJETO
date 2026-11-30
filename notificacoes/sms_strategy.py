from .notification_strategy import NotificationStrategy
from .events import SaleEvent


class SmsStrategy(NotificationStrategy):
    def send(self, sale_event: SaleEvent) -> None:
        print(f"[SMS] Venda realizada: {sale_event}")
