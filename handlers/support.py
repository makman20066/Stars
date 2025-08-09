from aiogram import Router, types, F
from keyboards import support_menu, faq_keyboard

router = Router()

@router.message(F.text.in_(["FAQ", "Поддержка", "FAQ/Поддержка"]))
async def support_entry(message: types.Message):
    await message.answer(
        "Выберите интересующий вас пункт или напишите свой вопрос:",
        reply_markup=support_menu()
    )

@router.message(F.text == "Задать вопрос оператору")
async def ask_operator(message: types.Message):
    await message.answer(
        "Пожалуйста, опишите ваш вопрос. Оператор свяжется с вами в ближайшее время."
    )
    # Тут можно добавить логику отправки сообщения админу или в канал

@router.message(F.text == "Частые вопросы")
async def show_faq(message: types.Message):
    await message.answer(
        "Частые вопросы:",
        reply_markup=faq_keyboard()
    )

@router.message(F.text == "Как купить звёзды?")
async def faq_buy(message: types.Message):
    await message.answer(
        "Чтобы купить звёзды, нажмите «Купить звёзды» в главном меню и следуйте инструкциям."
    )

@router.message(F.text == "Как получить деньги?")
async def faq_payout(message: types.Message):
    await message.answer(
        "Для вывода средств используйте раздел «Кошелёк» и следуйте подсказкам."
    )