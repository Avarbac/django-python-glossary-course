def validate_term_text(term, definition):
    """Return trimmed values and a dictionary of field errors."""
    term = term.strip()
    definition = definition.strip()
    errors = {}

    if not term:
        errors["term"] = "Введите название термина."
    elif len(term) > 100:
        errors["term"] = "Название термина должно содержать не более 100 символов."

    if not definition:
        errors["definition"] = "Введите определение."
    elif len(definition) > 1000:
        errors["definition"] = "Определение должно содержать не более 1000 символов."

    return term, definition, errors
