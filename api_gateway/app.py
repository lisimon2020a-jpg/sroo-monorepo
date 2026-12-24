"""API Gateway (SROO) - прокси к микросервисам через requests."""
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

ROUTES = {
    "/appeals": "http://localhost:5001",
    "/executors": "http://localhost:5002",
    "/integrations": "http://localhost:5003",
}


@app.route("/")
def index():
    """GET / - информация о шлюзе."""
    return jsonify({"service": "SROO API Gateway", "routes": ROUTES})


@app.route("/<path:subpath>", methods=["GET", "POST", "PUT"])
def proxy(subpath):
    """Проксировать запрос к нужному микросервису."""
    for prefix, base in ROUTES.items():
        if subpath.startswith(prefix.lstrip("/")):
            target = base + "/" + subpath
            try:
                resp = requests.request(
                    request.method,
                    target,
                    json=request.get_json(silent=True),
                    params=request.args,
                    timeout=30,
                )
                return (
                    resp.content,
                    resp.status_code,
                    {"Content-Type": "application/json"},
                )
            except requests.RequestException as exc:
                return jsonify({"error": str(exc)}), 503
    return jsonify({"error": "route not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)