from .validation import validate_term_text


def test_valid_term_text():
    term, definition, errors = validate_term_text(
        "  Переменная  ", "  Имя, связанное с объектом.  "
    )
    assert (term, definition) == ("Переменная", "Имя, связанное с объектом.")
    assert errors == {}


def test_empty_term_or_definition():
    _, _, term_errors = validate_term_text("", "Имя, связанное с объектом.")
    _, _, definition_errors = validate_term_text("Переменная", "")
    _, _, whitespace_errors = validate_term_text("Переменная", "   ")
    assert "term" in term_errors
    assert "definition" in definition_errors
    assert "definition" in whitespace_errors


def test_add_topic_get_shows_form(client):
    response = client.get("/topics/add/")
    assert response.status_code == 200
    assert b"<form " in response.content
