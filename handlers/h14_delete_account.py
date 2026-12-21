from aiogram import Router, F, Bot
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery

from config import ADMIN_ID
from database.utils import db_delete_user_by_telegram_id
from keyboards.inline import db_get_delete_confirm, get_settings_kb
from keyboards.reply import start_keyboard

router = Router()
@router.callback_query(F.data == 'delete_account')
async def delete_account(callback: CallbackQuery):
    '''предупреждение о удалении аккаунта'''
    await callback.message.edit_text(text='Вы уверены?',
                                     reply_markup=db_get_delete_confirm())

@router.callback_query(F.data == 'delete_confirm')
async def handle_confirm_delete(callback: CallbackQuery, bot: Bot):
    '''удаление аккаунта'''
    telegram_id = callback.from_user.id
    full_name = callback.from_user.full_name

    success = db_delete_user_by_telegram_id(telegram_id)
    if success:
        try:
            await callback.message.delete()
        except TelegramBadRequest:
            pass
        await callback.answer('Ваш аккаунт был удален. Пожалуйста зарешестрируйтесь!',
                              reply_markup=start_keyboard())
        await bot.send_message(ADMIN_ID, f'Пользователь <b>{full_name}</b>, id: <b>{telegram_id}</b> был удалён',
                               parse_mode='HTML')
    else:
        await callback.message.edit_text('Ошибка при удалении', reply_markup=get_settings_kb())