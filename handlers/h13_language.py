from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.utils import db_update_user_language
from keyboards.inline import get_language_kb, get_settings_kb

router = Router()

@router.callback_query(F.data == 'change_the_language')
async def change_the_language(callback: CallbackQuery):
    '''кнопка смена языка'''
    await callback.message.edit_text(
        'Выберите язык', reply_markup=get_language_kb())

@router.callback_query(F.data.startswith('lang_'))
async def handle_set_lang(callback: CallbackQuery):
    '''смена языка и в бд его'''
    new_lang = callback.data.split('_')[1]
    telegram_id = callback.from_user.id
    db_update_user_language(telegram_id, new_lang)
    text = 'язык изменён: русский' if new_lang == 'ru' else 'language_set: english'
    await callback.message.edit_text(text, reply_markup=get_settings_kb())