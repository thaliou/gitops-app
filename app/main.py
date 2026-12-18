"""demo-api : petite API utilisée pour démontrer la plateforme GitOps."""
import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(
        message="Bonjour depuis la plateforme GitOps (Tekton + ArgoCD + Gatekeeper)",
        version=os.getenv("APP_VERSION", "dev"),
        environment=os.getenv("APP_ENV", "local"),
        pod=socket.gethostname(),
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
