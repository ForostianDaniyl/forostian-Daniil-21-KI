from aiogram import F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from data import MAX_AGE, MIN_AGE, users
from filters import button
from keyboards import SAVE, SETTINGS, main_kb, save_kb
from states import SettingsForm

router = Router(name="settings")


@router.message(StateFilter(None), button(SETTINGS))
async def settings_start(message: Message, state: FSMContext) -> None:
    await state.set_state(SettingsForm.name)
    await message.answer("Напиши своє ім'я:", reply_markup=ReplyKeyboardRemove())


@router.message(SettingsForm.name, F.text)
async def settings_name(message: Message, state: FSMContext) -> None:
    name = message.text.strip()
    if not 1 <= len(name) <= 30:
        await message.answer("Ім'я має бути від 1 до 30 символів. Спробуй ще раз:")
        return

    await state.update_data(name=name)
    await state.set_state(SettingsForm.age)
    await message.answer(
        f"Тепер вкажи вік, анкети якого шукати ({MIN_AGE}–{MAX_AGE}):"
    )


@router.message(SettingsForm.age, F.text)
async def settings_age(message: Message, state: FSMContext) -> None:
    try:
        age = int(message.text.strip())
    except ValueError:
        age = None

    if age is None or not MIN_AGE <= age <= MAX_AGE:
        await message.answer(f"Введи число від {MIN_AGE} до {MAX_AGE} 🙂")
        return

    await state.update_data(age=age)
    data = await state.get_data()
    await state.set_state(SettingsForm.confirm)
    await message.answer(
        f"Ім'я: {data['name']}\nШукаю вік: {age}\n\n"
        f"Натисни {SAVE}, щоб зберегти і вийти.",
        reply_markup=save_kb,
    )


@router.message(SettingsForm.confirm, button(SAVE))
async def settings_save(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    users[message.from_user.id] = {"name": data["name"], "age": data["age"]}
    await state.clear()
    await message.answer("Збережено ✅", reply_markup=main_kb)
