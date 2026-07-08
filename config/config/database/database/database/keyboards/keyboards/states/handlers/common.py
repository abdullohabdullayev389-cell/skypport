from aiogram import Router, Command
from aiogram.types import Message
from sqlalchemy import select
from database.models import User
from database.connection import AsyncSessionLocal
from keyboards.inline import get_main_menu
from config.settings import settings
from utils.visual import generate_progress_bar

common_router = Router()

@common_router.message(Command("start"))
async def cmd_start(message: Message):
    async with AsyncSessionLocal() as session:
        stmt = select(User).where(User.telegram_id == message.from_user.id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()
        if not user:
            user = User(telegram_id=message.from_user.id, username=message.from_user.username, full_name=message.from_user.full_name)
            session.add(user)
            await session.commit()
            await session.refresh(user)
    p_bar = generate_progress_bar(user.xp, 1000)
    welcome_text = f"{settings.LOGO}{settings.DIVIDER}\nXush kelibsiz, <b>{user.full_name}</b>!\n\n⚡ <b>Status:</b>\n├ <b>Level:</b> {user.level}\n└ <b>Streak:</b> 🔥 {user.streak} kun\n\n📊 <b>Progress:</b>\n{p_bar}\n{settings.DIVIDER}"
    await message.answer(text=welcome_text, reply_markup=get_main_menu())
