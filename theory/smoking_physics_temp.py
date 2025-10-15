from telebot import types

def send_temp_info(bot, chat_id, message_id):
    text = """🌡️ *Температурные режимы:*
    
• *100°C* - испаряется пропиленгликоль, высвобождая ароматизатор
• *140-180°C* - начинает испаряться сахарный сироп
• *Выше 180°C* - испаряется глицерин

*Температура дыма:*
• При высвобождении из смеси: ~80°C
• В шахте: ~70°C
• После колбы с водой: ~25°C
• В шланге: ~20°C
• На выходе: комнатная температура"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("➡️ Устройство кальяна", callback_data="hookah_parts"),
        types.InlineKeyboardButton("🔙 Назад к физике", callback_data="smoking_physics")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )