from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from fsm import RegisterUser, CreateNewHabits
from keyboards import main
router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.set_state(RegisterUser.name)
    await message.answer("Привет, это трекер твоих привычек. Давай создадим тебе профиль. Для начала как тебя зовут?")


@router.message(RegisterUser.name, F.text)
async def register_name_input(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(RegisterUser.photo)
    await message.answer("Отлично, теперь отправь фото")

@router.message(RegisterUser.photo, F.photo)
async def register_photo_input(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo[-1].file_id)
    # TODO: gRPC отправить в бд
    await message.answer("Круто, Ваш профиль создан")
    data = await state.get_data()
    await message.answer_photo(message.photo[-1].file_id, caption=data["name"], keyboard=main)
    await state.clear()

async def show_profile(id: int):
    # запрос в бд
    return await data

@router.callback_query(F.data == "create_new_habits")
async def create_new_habits_callback(message: Message, state: FSMContext):
    await state.set_state(CreateNewHabits.title)
    await message.answer("Введите вашу новую привычку")

@router.message(CreateNewHabits.title, F.text)
async def create_new_habits_title(message: Message, state: FSMContext):
    #запрос в бд
    pass

@router.callback_query(F.data == "show_habits")
async def show_habits_callback(message: Message):
    # запрос в бд
    pass