"""Юнит-тесты для микросервиса Обращений (SROO)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from appeals_service.app import get_appeals  # noqa: E402


def test_get_appeals_returns_list():
    """get_appeals() возвращает список."""
    result = get_appeals()
    assert isinstance(result, list)


def test_get_appeals_not_empty():
    """Список обращений не пустой."""
    result = get_appeals()
    assert len(result) > 0


def test_get_appeals_filter_by_status():
    """Фильтр по статусу возвращает подмножество."""
    all_items = get_appeals()
    filtered = get_appeals(status="Новое")
    assert all(a["status"] == "Новое" for a in filtered)
    assert len(filtered) <= len(all_items)