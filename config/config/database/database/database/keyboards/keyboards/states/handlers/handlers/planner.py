from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from sqlalchemy import select
from database.models import User, Task
from database.connection import AsyncSessionLocal
from keyboards.planner import get_planner_menu, get_priority_keyboard
from keyboards.inline import get_main_menu
from states.planner import TaskCreationForm
from config.settings import settings

planner_router = Router()

@planner_router.callback_query(F.data == "menu_planner")
async def show_planner(callback: CallbackQuery):
    await callback.message.edit_text(
        text=f"{settings.LOGO}{settings.DIVIDER}\n📅 <b>Planner Bo'limi</b>\n\nBu yerda kunlik vazifalaringizni rejalashtirishingiz va tartibga solishingiz mumkin.",
        reply_markup=get_planner_menu()
    )

@planner_router.callback_query(F.data == "menu_back")
async def back_to_main(callback: CallbackQuery):
    await callback.message.edit_text(
        text=f"{settings.LOGO}{settings.DIVIDER}\nAsosiy menyuga qaytdingiz. Botni qayta yangilash uchun /start buyrug'ini bosing.",
        reply_markup=get_main_menu()
    )

@planner_router.callback_query(F.data == "task_add")
async def add_task_start(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("📝 Yangi vazifa nomini kiriting:")
    await state.set_state(TaskCreationForm.waiting_for_title)

@planner_router.message(TaskCreationForm.waiting_for_title)
async def process_task_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer("🟢 Vazifa ustuvorligini (Priority) tanlang:", reply_markup=get_priority_keyboard())
    await state.set_state(TaskCreationForm.waiting_for_priority)

@planner_router.callback_query(TaskCreationForm.waiting_for_priority, F.data.startswith("priority_"))
async def process_task_priority(callback: CallbackQuery, state: FSMContext):
    priority = callback.data.split("_")[1]
    data = await state.get_data()
    title = data.get("title")

    async with AsyncSessionLocal() as session:
        stmt = select(User).where(User.telegram_id == callback.from_user.id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()

        if user:
            new_task = Task(user_id=user.id, title=title, priority=priority)
            session.add(new_task)
            await session.commit()

    await state.clear()
    await callback.message.edit_text(
        text=f"✅ Vazifa muvaffaqiyatli qo'shildi!\n\n📌 <b>{title}</b> [{priority}]",
        reply_markup=get_planner_menu()
    )

@planner_router.callback_query(F.data == "tasks_view")
async def view_tasks(callback: CallbackQuery):
    async with AsyncSessionLocal() as session:
        stmt = select(Task).join(User).where(User.telegram_id == callback.from_user.id)
        result = await session.execute(stmt)
        tasks = result.scalars().all()

    if not tasks:
        text = f"{settings.LOGO}{settings.DIVIDER}\n📋 Hozircha sizda hech qanday vazifa yo'q."
    else:
        text = f"{settings.LOGO}{settings.DIVIDER}\n📋 <b>Sizning vazifalaringiz:</b>\n\n"
        for idx, task in enumerate(tasks, 1):
            status = "✅" if task.is_completed else "⏳"
            text += f"{idx}. {status} <b>{task.title}</b> [{task.priority}]\n"

    await callback.message.edit_text(text=text, reply_markup=get_planner_menu())
