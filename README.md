# TDE2 — Sistema de Notificações de Vendas

Protótipo acadêmico em Python para demonstrar a integração dos padrões **Observer** e **Strategy**. Ao registrar uma venda, o sistema publica um evento e executa estratégias de notificação por e-mail, SMS e log. Nesta versão, os canais apenas imprimem mensagens no terminal; não há envio real.

## Estrutura atual

tde2-notificacoes/
├── notificacoes/
│   ├── __init__.py
│   ├── events.py
│   ├── observer.py
│   ├── event_publisher.py
│   ├── notification_strategy.py
│   ├── email_strategy.py
│   ├── sms_strategy.py
│   ├── log_strategy.py
│   ├── notification_observer.py
│   └── sale_service.py
├── tests/
│   ├── test_strategy.py
│   └── test_integration.py
├── main.py
├── README.md
└── .gitignore

## O que já foi feito

- `SaleEvent` padroniza os dados da venda (`sale_id`, `product` e `amount`).
- `Observer` define o contrato `update(event)`.
- `EventPublisher` permite inscrever/remover observadores e publicar eventos.
- `NotificationStrategy` define o contrato comum `send(sale_event)`.
- `EmailStrategy`, `SmsStrategy` e `LogStrategy` implementam notificações simuladas no terminal.
- `NotificationObserver` conecta Observer a Strategy: ao receber um evento, executa a estratégia correspondente.
- `SaleService` cria um evento a cada venda e o publica.
- `main.py` conecta três observadores e demonstra uma venda de exemplo.
- Há testes de estratégia e de integração na pasta `tests/`.

## Como executar a demonstração

Abra o terminal na pasta raiz do projeto e rode:

```powershell
python main.py
```

A saída deve mostrar uma linha de e-mail, uma de SMS e uma de log para a venda de exemplo.

## Como executar os testes

Os testes usam `pytest`. Se ainda não estiver instalado:

```powershell
python -m pip install pytest
```

Depois, na pasta raiz do projeto:

```powershell
python -m pytest
```

## Onde paramos

A estrutura foi separada em pacote `notificacoes/` e pasta `tests/`. O fluxo demonstrativo está montado: `main.py` realiza uma venda, `SaleService` publica `SaleEvent`, `EventPublisher` notifica os observadores, e cada `NotificationObserver` executa uma Strategy.

## O que falta fazer

- Executar a demonstração e os testes após a reorganização e corrigir eventuais erros de importação.
- Reforçar os testes: verificar conteúdo/dados do evento, inscrição e remoção de observadores e que cada canal é chamado uma vez.
- Confirmar com o professor se e-mail e SMS simulados são suficientes ou se esperam integração externa.
- Revisar tratamento de entradas inválidas e decidir como lidar com falha em uma estratégia.
- Preparar diagrama de classes UML.
- Escrever a documentação técnica do projeto e completar o README conforme os critérios do professor.
- Revisar o código com o grupo, integrar as contribuições e publicar no GitHub.
- Conferir os requisitos oficiais do TDE e a entrega final (código, testes, UML e PDF de documentação).

## Contratos principais

- Observador: `update(event: SaleEvent) -> None`
- Estratégia: `send(sale_event: SaleEvent) -> None`
- Publicador: `subscribe(observer)`, `unsubscribe(observer)` e `publish(event)`
- Venda: `SaleService.make_sale(product, amount)`
