from telebot import types

def send_classic_cigar(bot, chat_id, message_id):
    text = """📋 *Технические карты*

*Классические забивки:*
• *Стаф кальян* - 25г (Для команды)
• *Кальян учредители* - 25г (Боссы)
• *Кальян представительский* - 25г (Рабочие встречи)
• *Классическая чаша* - 25г
• *Авторский микс* - 25г (Крутой микс)

*Специальные забивки:*
• *Кл и сигарный лист* - 17г + 8г сигарки
• *Кл на сигарном листе* - 20г сигарки
• *Грейп* - 30г
• *Анапас* - 30г"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )