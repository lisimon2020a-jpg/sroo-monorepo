"""Микросервис Интеграций (SROO)."""
from flask import Flask, jsonify

app = Flask(__name__)

SETTINGS = [
    {
        "key": "ПодключениеDeepSeek",
        "name": "DeepSeek",
        "url": "https://api.deepseek.com",
        "timeout": 90,
    },
    {
        "key": "Telegram",
        "name": "Telegram Bot",
        "url": "https://api.telegram.org",
        "timeout": 30,
    },
    {
        "key": "СервисДескЭлемент",
        "name": "1С:Элемент",
        "url": "https://element.example.local",
        "timeout": 90,
    },
]

HTTP_LOG = [
    {
        "id": 1,
        "action": "ОтправкаТекстаИИ",
        "http_status": 200,
    },
    {
        "id": 2,
        "action": "ПолучениеДанныхИзТГ",
        "http_status": 200,
    },
]


def get_settings():
    """Вернуть список настроек подключения."""
    return SETTINGS


def get_http_log():
    """Вернуть лог HTTP-запросов."""
    return HTTP_LOG


@app.route("/integrations/settings")
def list_settings():
    """GET /integrations/settings - настройки."""
    return jsonify(get_settings())


@app.route("/integrations/http-log")
def list_http_log():
    """GET /integrations/http-log - лог HTTP."""
    return jsonify(get_http_log())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)