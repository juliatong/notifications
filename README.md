# notifications

Renders customer alert messages from templates and sends them through the SMS/push provider.

- `POST /templates/preview` (YAML body): renders a template with its sample values.
- `POST /send` (JSON): renders and queues a message for one customer.

Test: `pip install -r requirements.txt -r requirements-dev.txt && pytest`. Python 3.12.

House rules: [docs/secure-coding-standard.md](docs/secure-coding-standard.md).
