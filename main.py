import logging
import sys
import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database import init_db
import handlers_admin
import handlers_user

# Loglarni yoqish
logging.basicConfig(level=logging.INFO, stream=sys.stdout)

async def on_startup(bot: Bot):
    # Bazani ishga tushirish
    init_db()
    print("✅ Baza ulandi.")
    
    # Mavjud webhookni o'chirish (polling rejimiga o'tish uchun)
    await bot.delete_webhook(drop_pending_updates=True)
    print("🚀 Bot ishga tushdi (long-polling rejimi).")

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Routerlarni ulash
    dp.include_router(handlers_admin.router)
    dp.include_router(handlers_user.router)

    # Startup hodisasi
    dp.startup.register(on_startup)

    # Pollingni boshlash
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot to'xtatildi.")