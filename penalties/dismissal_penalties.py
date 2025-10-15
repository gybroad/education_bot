from telebot import types

def send_dismissal_penalties(bot, chat_id, message_id):
    text = """🔸 **Увольнение**

• Хищение имущества, сокрытие чаевых, махинации со счетом
• Нахождение на рабочем месте в нетрезвом виде"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад к штрафам", callback_data="penalties_hookah"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )