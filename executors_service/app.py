"""Микросервис Исполнителей (SROO)."""
from flask import Flask, jsonify

app = Flask(__name__)

EXECUTORS = [
    {
        "id": 1,
        "name": "Иванов И. И.",
        "specialization": "НеисправностьОборудования",
        "score": 4.6,
        "open_count": 2,
    },
    {
        "id": 2,
        "name": "Петров П. П.",
        "specialization": "КонсультацияПоЗапчастям",
        "score": 3.8,
        "open_count": 1,
    },
    {
        "id": 3,
        "name": "Сидоров С. С.",
        "specialization": "ВопросПоДоговору",
        "score": 2.5,
        "open_count": 0,
    },
]


def get_executors(specialization=None):
    """Вернуть список исполнителей, опционально по специализации."""
    if specialization is None:
        return EXECUTORS
    return [e for e in EXECUTORS if e["specialization"] == specialization]


@app.route("/executors")
def list_executors():
    """GET /executors - список исполнителей."""
    return jsonify(get_executors())


@app.route("/executors/<int:exec_id>")
def get_executor(exec_id):
    """GET /executors/<id> - карточка исполнителя."""
    for e in EXECUTORS:
        if e["id"] == exec_id:
            return jsonify(e)
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)