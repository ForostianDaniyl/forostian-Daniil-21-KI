import random

from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from data import PROFILES, users
from filters import button
from keyboards import LIKE, SEARCH, SETTINGS, SLEEP, main_kb, search_kb
from states import BrowseForm

router = Router(name="search")


def format_profile(profile: tuple, age: int) -> str:
    name, city, about = profile
    return f"{name}, {age}, {city}\n\n{about}"


async def show_next(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    queue: list = data.get("queue", [])

    if not queue:
        await state.clear()
        await message.answer(
            "Анкети закінчились 😴 Спробуй пізніше або зміни вік у налаштуваннях.",
            reply_markup=main_kb,
        )
        return

    profile = queue.pop(0)
    await state.update_data(queue=queue)
    await message.answer(format_profile(profile, data["age"]), reply_markup=search_kb)


@router.message(StateFilter(None), button(SEARCH))
async def search_start(message: Message, state: FSMContext) -> None:
    user = users.get(message.from_user.id)
    if not user:
        await message.answer(f"Спочатку натисни {SETTINGS} і вкажи ім'я та вік 🙂")
        return

    queue = list(PROFILES[user["age"]])
    random.shuffle(queue)
    await state.set_state(BrowseForm.watching)
    await state.update_data(queue=queue, age=user["age"])
    await message.answer(f"Шукаю анкети віком {user['age']}... 👀")
    await show_next(message, state)


@router.message(BrowseForm.watching, button(LIKE))
async def like(message: Message, state: FSMContext) -> None:
    await message.answer("Лайк надіслано ❤️")
    await show_next(message, state)


@router.message(BrowseForm.watching, button(SLEEP))
async def sleep(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Пошук зупинено 😴", reply_markup=main_kb)
