from dataclasses import dataclass


@dataclass
class SaleEvent:
    sale_id: int
    product: str
    amount: float