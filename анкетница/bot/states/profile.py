from aiogram.fsm.state import StatesGroup, State


class ProfileStates(StatesGroup):
    waiting_name = State()
    waiting_minecraft = State()
    waiting_age = State()
    waiting_about = State()
