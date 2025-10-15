from telebot import types

def send_bowls_materials(bot, chat_id, message_id):
    text = """🏺 *Типы материалов чаш*

*Керамические:*
• *Терракота* - высокая пористость (20%), быстро "течёт"
• *Майолика* - пористость 12-16%, большинство чаш на рынке
• *Шамот* - пористость до 10%, жаропрочный, требует прогрева
• *Фаянс* - мелкопористый, хрупкий
• *Полуфарфор* - низкая пористость (8%), надежный

*Другие материалы:*
• *Силикон* - непористый, сложно регулировать температуру
• *Алюминий* - высокая теплопроводность, только для жаростойких смесей
• *Боросиликатное стекло* - жаропрочное, выдерживает перепады температур
• *Талькохлорит* - натуральный камень, тяжелый и дорогой

*Глазурь:*
• Защищает от влаги
• Повышает теплопроводность
• Сложнее контролировать температуру
• Не для новичков"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Физика материалов", callback_data="bowls_physics"),
        types.InlineKeyboardButton("➡️ Конструкции чаш", callback_data="bowls_designs"),
        types.InlineKeyboardButton("🔙 Назад к чашам", callback_data="bowls")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )