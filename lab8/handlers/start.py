from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards import SEARCH, SETTINGS, main_kb

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "Привіт! Це бот знайомств наосліп 💘\n\n"
        f"{SETTINGS} — вказати ім'я та вік пошуку\n"
        f"{SEARCH} — шукати знайомства",
        reply_markup=main_kb,
    )
