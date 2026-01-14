from aiogram.fsm.state import State, StatesGroup

class RegisterUser(StatesGroup):
    name = State()
    photo = State()


class CreateNewHabits(StatesGroup):
    title = State()