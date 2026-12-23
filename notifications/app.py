"""Customer notifications: renders alert messages from templates and sends them through the SMS/push provider."""
import os

import requests
import yaml
from flask import Flask, jsonify, request

PROVIDER_URL = os.environ.get("PROVIDER_URL", "http://localhost:9000/messages")

app = Flask(__name__)


def render(template: dict) -> str:
    return template["text"].format(**template.get("sample", {}))


@app.post("/templates/preview")
def preview():
    # The channel teams author templates in YAML and preview them here before publishing.
    try:
        template = yaml.safe_load(request.data)
    except yaml.YAMLError:
        return jsonify({"error": "Invalid YAML template."}), 400
    return jsonify({"preview": render(template)})


@app.post("/send")
def send():
    body = request.get_json()
    message = body["text"].format(**body.get("values", {}))
    resp = requests.post(
        PROVIDER_URL,
        json={"to": body["customerId"], "channel": body.get("channel", "push"), "message": message},
        timeout=5,
    )
    resp.raise_for_status()
    return jsonify({"status": "queued"}), 202
