from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Создать новую привычку", callback_data="create_new_habits"),
     InlineKeyboardButton(text="Посмотреть список привычек", callback_data="show_habits")],
])