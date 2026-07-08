from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup

def get_main_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🧠 Learn", callback_data="menu_learn")
    builder.button(text="📅 Planner", callback_data="menu_planner")
    builder.button(text="📊 Progress", callback_data="menu_progress")
    builder.button(text="🏆 Community", callback_data="menu_community")
    builder.button(text="👤 Profile", callback_data="menu_profile")
    builder.adjust(2, 2, 1)
    return builder.as_markup()
