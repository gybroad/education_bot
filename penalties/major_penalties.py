from telebot import types

def send_major_penalties(bot, chat_id, message_id):
    text = """🔸 **Серьёзные проступки - 3000₽**

• Подача позиции до пробития по кассе
• Нахождение на рабочем месте без формы
• Выход на работу с запахом перегара
• Хамство по отношению к гостям"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад к штрафам", callback_data="penalties_hookah"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )