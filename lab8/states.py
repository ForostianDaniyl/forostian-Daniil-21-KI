from aiogram.fsm.state import State, StatesGroup


class SettingsForm(StatesGroup):
    name = State()
    age = State()
    confirm = State()


class BrowseForm(StatesGroup):
    watching = State()
