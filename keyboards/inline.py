from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import ADMIN_ID
from database.utils import db_get_all_category, db_get_finally_price, db_get_products


@@ -12,24 +13,26 @@ def create_category_menu(chat_id):
    total_price = db_get_finally_price(chat_id)

    builder = InlineKeyboardBuilder()
    builder.button(text= f'корзина заказа ({total_price if total_price else 0}₽)',
    builder.button(text=f'корзина заказа ({total_price if total_price else 0}₽)', callback_data='корзина заказа')
    [builder.button(text=category.category_name, callback_data= f'category_{category.id}') for category in categories]
                   )
    [builder.button(text=category.category_name, callback_data=f'category_{category.id}') for category in categories]

    builder.adjust(2, 1)
    return builder.as_markup()


def show_product_by_category(category_id):
    '''Демонстрация товаров по категориям'''
    product = db_get_products(category_id)
    builder = InlineKeyboardBuilder()
    [builder.button(text=product.product_name, callback_data = f'product_view_{product.id}') for product in product]
    [builder.button(text=product.product_name, callback_data=f'product_view_{product.id}') for product in product]
    builder.adjust(3)
    builder.row(InlineKeyboardButton(text='◀ Назад', callback_data='return_to_category'))
    return builder.as_markup(resize_keyboard=True)

def quantity_cart_controls(quantity : int = 1):

def quantity_cart_controls(quantity: int = 1):
    '''Изменение количества товара в корзине'''
    builder = InlineKeyboardBuilder()
    builder.button(text='➖', callback_data='action -')
@@ -42,6 +45,7 @@ def quantity_cart_controls(quantity : int = 1):

    return builder.as_markup(resize_keyboard=True)


def cart_actions_kb():
    '''кнопка оформления, удаленич и добавления товаров в корзину'''
    builder = InlineKeyboardBuilder()
@@ -51,4 +55,26 @@ def cart_actions_kb():
        InlineKeyboardButton(text='Добавить товар', callback_data='choose_add'),
    )
    builder.adjust(1, 2)
    return builder.as_markup()


def get_settings_kb():
    '''Настройки'''
    builder = InlineKeyboardBuilder()
    builder.button(text='сменить язык', callback_data='delete_account')
    if ADMIN_ID:
        builder.button(text='Связаться с админом', url=f'tg://user?id={ADMIN_ID}')
    builder.button(text='Назад', callback_data='back_to_menu')
    builder.adjust(1)


def get_language_kb():
    '''выбор языка'''
    builder = InlineKeyboardBuilder()
    builder.button(text='русский', callback_data='lang_ru')
    builder.button(text='english', callback_data='lang_en')
    builder.button(text="назад", callback_data='settings_menu')
    builder.adjust(1)
    return builder.as_markup()


def db_get_delete_confirm():
    builder = InlineKeyboardBuilder()
    bulder.button(text='да', callback_data='confirm_delete')
    bulder.button(text='нет, callback_data='settings_menu')
    builder.adjust(2)
    return builder.as_markup()
