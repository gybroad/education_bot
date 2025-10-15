from telebot import types

def send_mix_info(bot, chat_id, message_id):
    text = """🧪 *Состав табачной смеси:*

*Основной состав (Музеель):*
• Табачный лист (абсорбент)
• Сахарная патока (связующий компонент)
• Пропиленгликоль
• Ароматизаторы
• Глицерин

*Добавки:*
• Жидкий никотин
• Краситель
• Кислоты (щелочи)
• Спирты
• Консерванты"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Устройство кальяна", callback_data="hookah_parts"),
        types.InlineKeyboardButton("🔙 Назад к физике", callback_data="smoking_physics")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )