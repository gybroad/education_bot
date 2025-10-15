from telebot import types

def send_beinglate_penalties(bot, chat_id, message_id):
    text = """🔸 **Опоздания**

• Невыход на работу без уведомления администрации (минимум за 10 часов) - 5000₽ или увольнение
• Опоздание на работу более, чем на 10 минут - 500₽
• Опоздание на работу более, чем на 30 минут - 1000₽
• Опоздание на работу более, чем на 59 минут - 3000₽"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад к штрафам", callback_data="penalties_hookah"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )