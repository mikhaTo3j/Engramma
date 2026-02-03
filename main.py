import asyncio
import logging
from os import name

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramNetworkError

from config import BOT_TOKEN
from database.db import init_db

from handlers.common import router as common_router
from handlers.glossary import router as glossary_router
from handlers.user_glossary import router as user_glossary_router

async def main():
    logging.basicConfig(level=logging.INFO)
    init_db()

    bot = Bot(
        BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    dp.include_router(common_router)
    dp.include_router(glossary_router)
    dp.include_router(user_glossary_router)

    try:
        await bot.delete_webhook(drop_pending_updates=True)
    except TelegramNetworkError as e:
        print("❌ Нет доступа к Telegram API (api.telegram.org:443).")
        print("   Проверь VPN/прокси/фаервол/сеть.")
        print("   Ошибка:", e)
        await bot.session.close()
        return

    print("✅ BOT STARTED")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if name == "__main__":
    asyncio.run(main())