from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from utils import get_star_packages

# Главное меню
def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Купить звёзды")],
            [KeyboardButton(text="Кошелёк"), KeyboardButton(text="Профиль")],
            [KeyboardButton(text="FAQ/Поддержка")],
        ],
        resize_keyboard=True
    )

# Клавиатуры для выбора пакета звёзд
def star_amounts_keyboard():
    kb = InlineKeyboardMarkup(row_width=2)
    for amount, price in get_star_packages():
        kb.add(
            InlineKeyboardButton(
                text=f"{amount} ⭐ ({price} RUB)",
                callback_data=f"buy_{amount}"
            )
        )
    return kb

def buy_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="100⭐", callback_data="buy_amount_100"),
                InlineKeyboardButton(text="500⭐", callback_data="buy_amount_500"),
            ],
            [
                InlineKeyboardButton(text="1000⭐", callback_data="buy_amount_1000"),
                InlineKeyboardButton(text="Свое количество", callback_data="buy_amount_custom"),
            ],
        ]
    )

def amount_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="100", callback_data="buy_amount_100"),
                InlineKeyboardButton(text="500", callback_data="buy_amount_500"),
                InlineKeyboardButton(text="1000", callback_data="buy_amount_1000"),
            ],
            [InlineKeyboardButton(text="Назад", callback_data="buy_back")],
        ]
    )

def payment_methods_keyboard(amount):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="СПБ", callback_data=f"buy_pay_{amount}_spb"),
                InlineKeyboardButton(text="Карта", callback_data=f"buy_pay_{amount}_card"),
            ],
            [InlineKeyboardButton(text="Назад", callback_data="buy_back")],
        ]
    )

def confirm_keyboard(amount, method):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Подтвердить покупку", callback_data=f"buy_confirm_{amount}_{method}"
                )
            ],
            [InlineKeyboardButton(text="Отмена", callback_data="buy_back")],
        ]
    )

def update_rate_keyboard():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton(text="🔁 Обновить курс", callback_data="update_rate"))
    return kb

# Кошелек
def wallet_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Пополнить баланс"), KeyboardButton(text="Вывести средства")],
            [KeyboardButton(text="История операций"), KeyboardButton(text="Назад")],
        ],
        resize_keyboard=True
    )

def deposit_methods_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="СПБ", callback_data="deposit_spb"),
                InlineKeyboardButton(text="Банковская карта", callback_data="deposit_card"),
            ]
        ]
    )

def withdraw_methods_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="СПБ", callback_data="withdraw_spb"),
                InlineKeyboardButton(text="Банковская карта", callback_data="withdraw_card"),
            ]
        ]
    )

# Профиль
def profile_menu():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Назад")]],
        resize_keyboard=True
    )

# Поддержка и FAQ
def support_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Частые вопросы")],
            [KeyboardButton(text="Задать вопрос оператору")],
            [KeyboardButton(text="Назад")],
        ],
        resize_keyboard=True
    )

def faq_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Как купить звёзды?")],
            [KeyboardButton(text="Как получить деньги?")],
            [KeyboardButton(text="Назад")],
        ],
        resize_keyboard=True
    )