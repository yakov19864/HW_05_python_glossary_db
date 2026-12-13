import pytest
from glossary.storage import validate_term_fields


def test_valid_term_fields_pass():
    """Корректные term и definition проходят проверку"""
    errors = validate_term_fields("Список", "Изменяемая коллекция объектов")
    assert errors == []


def test_empty_fields_rejected():
    """Пустой term и пустое definition отклоняются"""
    errors_term = validate_term_fields("", "что-то")
    assert len(errors_term) == 1
    assert "Термин" in errors_term[0]

    errors_def = validate_term_fields("Термин", "   ")
    assert len(errors_def) == 1
    assert "Определение" in errors_def[0]


@pytest.mark.django_db
def test_topics_add_page_returns_form(client):
    """GET /topics/add/ возвращает 200 и содержит <form>"""
    response = client.get("/topics/add/")
    assert response.status_code == 200
    assert b"<form" in response.content
