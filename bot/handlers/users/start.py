from aiogram import types
from aiogram.filters import CommandStart

from bot.loader import dp


@dp.message(CommandStart())
async def bot_start(message: types.Message):
    await message.answer(f"Assalomu Alaykum.")



@dp.message()
async def send_contact(message: types.Message):
    msg = str(message.reply_to_message.message_id)
    print(msg)
    await message.answer(msg)
