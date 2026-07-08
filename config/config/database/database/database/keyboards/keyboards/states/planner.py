from aiogram.fsm.state import StatesGroup, State

class TaskCreationForm(StatesGroup):
    waiting_for_title = State()
    waiting_for_priority = State()
