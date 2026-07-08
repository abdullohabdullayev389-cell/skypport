import asyncio
import logging
from aiogram import Bot, Dispatcher
from config.settings import settings
from database.models import Base
from database.connection import engine
from handlers.common import common_router
from handlers.planner import planner_router

logging.basicConfig(level=logging.INFO)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def main():
    await init_db()
    bot = Bot(token=settings.BOT_TOKEN, parse_mode="HTML")
    dp = Dispatcher()
    dp.include_router(common_router)
    dp.include_router(planner_router)
    print("SKYPORTX muvaffaqiyatli ishga tushdi!")
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())
