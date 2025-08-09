from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from keyboards import main_menu
# from models import get_user_card, save_user_card  # раскомментируй, если используешь эти функции

router = Router()

# Описываем состояния для профиля
class ProfileStates(StatesGroup):
    waiting_for_card = State()

@router.message(F.command("start"))
@router.message(F.text.lower() == "/start")
async def cmd_start(message: types.Message, state: FSMContext):
    # Можно проверить, есть ли уже сохранённая карта:
    # card = get_user_card(message.from_user.id)
    # if card:
    #     await message.answer("Добро пожаловать! Ваш профиль активен.", reply_markup=main_menu())
    #     return
    await message.answer(
        "Пожалуйста, укажите номер вашей банковской карты, куда будут перечисляться деньги за продажу звёзд:"
    )
    await state.set_state(ProfileStates.waiting_for_card)

@router.message(ProfileStates.waiting_for_card)
async def process_card(message: types.Message, state: FSMContext):
    card_number = message.text.strip()
    # Простейшая валидация
    if not card_number.isdigit() or len(card_number) < 8:
        await message.answer("Это не похоже на номер карты. Попробуйте снова.")
        return
    # save_user_card(message.from_user.id, card_number)  # раскомментируй, если используешь
    await message.answer(
        "Карта сохранена! Теперь вы можете пользоваться всеми возможностями бота.",
        reply_markup=main_menu()
    )
    await state.clear()