import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from config import BOT_TOKEN
from handlers.start import router as start_router
from handlers.wallet import router as wallet_router
from handlers.profile import router as profile_router
from handlers.buy import router as buy_router
from handlers.support import router as support_router
from handlers.fallback import router as fallback_router

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Регистрируем все роутеры
    dp.include_router(start_router)
    dp.include_router(wallet_router)
    dp.include_router(profile_router)
    dp.include_router(buy_router)
    dp.include_router(support_router)
    dp.include_router(fallback_router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())