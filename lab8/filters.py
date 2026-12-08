from aiogram import F


def _norm(text: str) -> str:
    # Telegram інколи додає/прибирає невидимий символ \ufe0f в емодзі (❤️, ⚙️),
    # тому порівнюємо без нього.
    return text.replace("\ufe0f", "").strip()


def button(label: str):
    """Фільтр: текст повідомлення дорівнює тексту кнопки."""
    target = _norm(label)
    return F.text.func(lambda t: isinstance(t, str) and _norm(t) == target)
