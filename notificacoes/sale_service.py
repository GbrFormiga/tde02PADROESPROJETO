from .event_publisher import EventPublisher
from .events import SaleEvent


class SaleService:
    def __init__(self, publisher: EventPublisher) -> None:
        self._publisher = publisher
        self._next_sale_id = 1

    def make_sale(self, product: str, amount: float) -> SaleEvent:
        event = SaleEvent(
            sale_id=self._next_sale_id,
            product=product,
            amount=amount,
        )
        self._next_sale_id += 1
        self._publisher.publish(event)
        return event
