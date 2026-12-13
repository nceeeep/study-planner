"""Проверка названия задания учебного планера."""


def normalize_title(title: str) -> str:
    """Вернуть название без краевых пробелов или сообщить об ошибке."""
    normalized = title.strip()
    if not 1 <= len(normalized) <= 100:
        raise ValueError("Название должно содержать от 1 до 100 символов.")
    return normalized
