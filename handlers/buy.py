from aiogram import Router, types, F
from keyboards import buy_menu, amount_keyboard, payment_methods_keyboard, confirm_keyboard
from services.exchange import get_current_rate
from services.payments import create_payment
from models import add_user_order, get_user
from messages import buy_welcome, buy_amount_selected, buy_payment_method, buy_confirm, buy_success

router = Router()

@router.message(F.text == "Купить звёзды")
async def buy_entry(message: types.Message):
    rate = get_current_rate()
    await message.answer(buy_welcome(rate), reply_markup=buy_menu())

@router.callback_query(F.data.startswith("buy_amount_"))
async def choose_amount(callback_query: types.CallbackQuery):
    amount = int(callback_query.data.split("_")[-1])
    rate = get_current_rate()
    total = round(amount * rate, 2)
    await callback_query.message.answer(
        buy_amount_selected(amount, rate, total),
        reply_markup=payment_methods_keyboard(amount)
    )

@router.callback_query(F.data.startswith("buy_pay_"))
async def choose_payment_method(callback_query: types.CallbackQuery):
    payload = callback_query.data.split("_")
    amount = int(payload[2])
    method = payload[3]
    rate = get_current_rate()
    total = round(amount * rate, 2)
    await callback_query.message.answer(
        buy_payment_method(amount, rate, total, method),
        reply_markup=confirm_keyboard(amount, method)
    )

@router.callback_query(F.data.startswith("buy_confirm_"))
async def confirm_order(callback_query: types.CallbackQuery):
    payload = callback_query.data.split("_")
    amount = int(payload[2])
    method = payload[3]
    rate = get_current_rate()
    total = round(amount * rate, 2)
    user = get_user(callback_query.from_user.id)
    # Сохраняем заказ (в базе/модели)
    order = add_user_order(user["id"], amount, total, method, rate)
    # Генерируем платёж (заглушка или реальный вызов create_payment)
    payment_info = create_payment(user["id"], amount, total, method)
    await callback_query.message.answer(
        buy_confirm(amount, rate, total, method, payment_info),
        reply_markup=None
    )
    # Можно добавить уведомление админу или в канал
    await callback_query.message.answer(buy_success(amount, total))
