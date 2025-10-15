from telebot import types

def send_bowls_history(bot, chat_id, message_id):
    text = """📜 *История и виды чаш*

*Эволюция чаш:*
1. *Прямоточные* (Турция) - несколько воздухотоков на дне
2. *Phunnel* (Эрик Хоффман) - вулкан посередине
3. *Vortex* (Германия) - воздухотоки в стенках/основании

*4 основных вида:*
1. *Опдокупфанел* - традиционные, Ближний Восток
2. *Прямотоки* - 60% современного производства
3. *Фанелы* - плавный нагрев, сироп остается в чаше
4. *Вортекс* - улучшенная циркуляция воздуха

*Особенности фанелов:*
• Гармония, Alien, Pico и другие подвиды
• Циркуляция через основной воздухоток
• Плавный и мягкий нагрев
• Сохранение сиропа в чаше
• Легкость в обращении"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Конструкции чаш", callback_data="bowls_designs"),
        types.InlineKeyboardButton("🔙 Назад к чашам", callback_data="bowls")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )