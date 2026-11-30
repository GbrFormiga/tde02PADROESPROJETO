from notificacoes.email_strategy import EmailStrategy
from notificacoes.event_publisher import EventPublisher
from notificacoes.log_strategy import LogStrategy
from notificacoes.notification_observer import NotificationObserver
from notificacoes.sale_service import SaleService
from notificacoes.sms_strategy import SmsStrategy


def test_sale_notifies_all_strategies(capsys):
    publisher = EventPublisher()
    publisher.subscribe(NotificationObserver(EmailStrategy()))
    publisher.subscribe(NotificationObserver(SmsStrategy()))
    publisher.subscribe(NotificationObserver(LogStrategy()))

    sale_service = SaleService(publisher)
    sale_service.make_sale("Teclado", 199.90)

    output = capsys.readouterr().out
    assert "[E-mail]" in output
    assert "[SMS]" in output
    assert "[Log]" in output
