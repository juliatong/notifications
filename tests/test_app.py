import yaml

from notifications.app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_preview_renders_the_template():
    body = b"text: 'Transfer of SGD {amount} to {payee} completed.'\nsample:\n  amount: '250.00'\n  payee: 'Tan Wei Ling'\n"
    resp = client().post("/templates/preview", data=body, content_type="application/x-yaml")
    assert resp.status_code == 200
    assert resp.get_json()["preview"] == "Transfer of SGD 250.00 to Tan Wei Ling completed."


def test_preview_uses_the_safe_yaml_loader(monkeypatch):
    load = yaml.load

    def safe_load_only(stream, Loader):
        assert Loader is yaml.SafeLoader
        return load(stream, Loader=Loader)

    monkeypatch.setattr(yaml, "load", safe_load_only)
    resp = client().post("/templates/preview", data=b"text: Preview", content_type="application/x-yaml")
    assert resp.status_code == 200
    assert resp.get_json() == {"preview": "Preview"}


def test_preview_rejects_malformed_yaml():
    resp = client().post("/templates/preview", data=b"text: [", content_type="application/x-yaml")
    assert resp.status_code == 400
    assert resp.get_json() == {"error": "Invalid YAML template."}


def test_send_queues_the_message(monkeypatch):
    sent = {}

    class FakeResponse:
        def raise_for_status(self):
            pass

    def fake_post(url, json, timeout):
        sent.update(json)
        return FakeResponse()

    monkeypatch.setattr("notifications.app.requests.post", fake_post)
    resp = client().post(
        "/send",
        json={"customerId": "C-1029", "text": "Your card ending {last4} was used.", "values": {"last4": "4821"}},
    )
    assert resp.status_code == 202
    assert sent == {"to": "C-1029", "channel": "push", "message": "Your card ending 4821 was used."}
