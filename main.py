import asyncio
from get_text_horoscope import get_text_horoscope
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.handlers import CallbackQueryHandler
from aiogram.types import Message, CallbackQuery
import logging
from keyboard import get_zodiac_keyboard
from config import TOKEN
router= Router()




@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(text = "Привет. Выбери свой знак зодиака:", reply_markup=get_zodiac_keyboard())

@router.callback_query()
async def get_horoscope(call: CallbackQuery):
    await call.answer()
    zodiac = call.data
    text= await get_text_horoscope(zodiac=zodiac)
    await call.message.edit_text(text)


async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

asyncio.run(main())
