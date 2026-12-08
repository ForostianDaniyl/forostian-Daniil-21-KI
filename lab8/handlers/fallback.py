from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.types import Message

from keyboards import LIKE, SAVE, SLEEP, main_kb, save_kb, search_kb
from states import BrowseForm, SettingsForm

router = Router(name="fallback")


@router.message(SettingsForm.name)
async def name_hint(message: Message) -> None:
    await message.answer("Напиши ім'я текстом ✍️")


@router.message(SettingsForm.age)
async def age_hint(message: Message) -> None:
    await message.answer("Введи вік числом 🙂")


@router.message(SettingsForm.confirm)
async def confirm_hint(message: Message) -> None:
    await message.answer(f"Натисни {SAVE}, щоб зберегти і вийти.", reply_markup=save_kb)


@router.message(BrowseForm.watching)
async def browse_hint(message: Message) -> None:
    await message.answer(
        f"Користуйся кнопками: {LIKE} — подобається, {SLEEP} — закінчити пошук.",
        reply_markup=search_kb,
    )


@router.message(StateFilter(None))
async def unknown(message: Message) -> None:
    await message.answer("Обери дію в меню 👇", reply_markup=main_kb)
