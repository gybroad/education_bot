from telebot import types

def send_hookah_day2(bot, chat_id, message_id):
    text = """📋 *План адаптации кальянного мастера - День 2*

🔹 *Сервис и коммуникация*

🎯 *Темы и навыки:*
─────────────────
• Стандарты обслуживания
• Работа с гостем  
• Обработка жалоб
• Навыки миксологии
• Работа с жаром

🎯 *Цели дня:*
─────────────────
• Эффективное взаимодействие
• Повышение качества сервиса
• Понимание обязанностей """

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ День 1", callback_data="hookah_day1"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_internship")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )