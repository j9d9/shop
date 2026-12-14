from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from keyboards.inline import get_settings_kb
from keyboards.reply import get_main_menu

router = Router()

@router.message(F.text == 'Настройки🫆')
async def handle_settings_menu(message: Message):
    '''Настройки в боте'''
    await message.answer('настройки', reply_markup=get_settings_kb())

@router.callback_query(F.data == 'back_to_menu')
async def handle_back_to_main_menu(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer('главное меню ↓', reply_markup=get_main_menu())