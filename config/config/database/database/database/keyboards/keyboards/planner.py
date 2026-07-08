from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup

def get_planner_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="➕ Yangi Vazifa", callback_data="task_add")
    builder.button(text="📋 Mening Vazifalarim", callback_data="tasks_view")
    builder.button(text="« Orqaga", callback_data="menu_back")
    builder.adjust(1)
    return builder.as_markup()

def get_priority_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🟢 LOW", callback_data="priority_LOW")
    builder.button(text="🟡 MEDIUM", callback_data="priority_MEDIUM")
    builder.button(text="🔴 HIGH", callback_data="priority_HIGH")
    builder.adjust(1)
    return builder.as_markup()
