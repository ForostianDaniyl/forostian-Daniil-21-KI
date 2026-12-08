from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

LIKE = "❤️"
SLEEP = "💤"
SEARCH = "🔍"
SETTINGS = "⚙️"
SAVE = "⚡"

main_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=SEARCH), KeyboardButton(text=SETTINGS)]],
    resize_keyboard=True,
)

search_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=LIKE), KeyboardButton(text=SLEEP)]],
    resize_keyboard=True,
)

save_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=SAVE)]],
    resize_keyboard=True,
)
