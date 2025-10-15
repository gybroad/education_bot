from telebot import types

def send_hookah_day1(bot, chat_id, message_id):
    text = """📋 *План адаптации кальянного мастера - День 1*

🔹 *Введение и знакомство*

🎯 *Темы и навыки:*
─────────────────
• Роль кальянного мастера
• Стандарты внешнего вида  
• Знакомство с командой и баром
• Знакомство с инвентарем
• Гигиена и уход за оборудованием

🎯 *Цели дня:*
─────────────────
• Понимание обязанностей
• Ознакомление с рабочим местом
• Установление контакта с коллегами"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("➡️ День 2", callback_data="hookah_day2"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_internship")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )