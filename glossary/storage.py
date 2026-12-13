def validate_term_fields(term: str, definition: str) -> list[str]:
    """Проверяет term и definition после strip()."""
    errors = []
    term = term.strip()
    definition = definition.strip()

    if not term:
        errors.append("Термин не может быть пустым")
    elif len(term) > 100:
        errors.append("Термин не должен превышать 100 символов")

    if not definition:
        errors.append("Определение не может быть пустым")
    elif len(definition) > 1000:
        errors.append("Определение не должно превышать 1000 символов")

    return errors


def validate_topic_name(name: str) -> list[str]:
    """Проверяет name темы после strip()"""
    errors = []
    name = name.strip()
    if not name:
        errors.append("Название темы не может быть пустым")
    elif len(name) > 80:
        errors.append("Название темы не должно превышать 80 символов")
    return errors
