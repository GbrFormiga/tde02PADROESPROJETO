from notificacoes.events import SaleEvent
from notificacoes.email_strategy import EmailStrategy
from notificacoes.log_strategy import LogStrategy
from notificacoes.sms_strategy import SmsStrategy


event = SaleEvent(sale_id=1, product="Teclado", amount=199.90)

for strategy in [EmailStrategy(), SmsStrategy(), LogStrategy()]:
    strategy.send(event)
