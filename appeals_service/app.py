"""Микросервис Обращений (SROO)."""
from flask import Flask, jsonify

app = Flask(__name__)

APPEALS = [
    {
        "id": 1,
        "code": "1001",
        "name": "Линия встала, нужен подшипник",
        "type": "НеисправностьОборудования",
        "priority": 5,
        "status": "Новое",
    },
    {
        "id": 2,
        "code": "1002",
        "name": "Консультация по запчастям",
        "type": "КонсультацияПоЗапчастям",
        "priority": 3,
        "status": "ВРаботе",
    },
    {
        "id": 3,
        "code": "1003",
        "name": "Вопрос по договору",
        "type": "ВопросПоДоговору",
        "priority": 3,
        "status": "Закрыто",
    },
]


def get_appeals(status=None):
    """Вернуть список обращений, опционально по статусу."""
    if status is None:
        return APPEALS
    return [a for a in APPEALS if a["status"] == status]


@app.route("/appeals")
def list_appeals():
    """GET /appeals - список обращений."""
    return jsonify(get_appeals())


@app.route("/appeals/<int:appeal_id>")
def get_appeal(appeal_id):
    """GET /appeals/<id> - карточка обращения."""
    for a in APPEALS:
        if a["id"] == appeal_id:
            return jsonify(a)
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)