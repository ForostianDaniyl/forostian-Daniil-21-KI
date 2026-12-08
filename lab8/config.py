import os
from pathlib import Path

from dotenv import load_dotenv

# .env шукаємо поруч із цим файлом, незалежно від того, звідки запущено бота.
# Файл .env є в .gitignore, тому токен не потрапляє в git.
load_dotenv(Path(__file__).resolve().parent / ".env")

BOT_TOKEN = (os.getenv("BOT_TOKEN") or "").strip()

if not BOT_TOKEN or BOT_TOKEN == "your_token_here":
    raise RuntimeError(
        "BOT_TOKEN не знайдено. Скопіюй .env.example як .env і встав свій токен."
    )
