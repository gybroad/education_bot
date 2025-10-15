from telebot import types

def send_medium_penalties(bot, chat_id, message_id):
    text = """🔸 **Средние нарушения - 1000₽**

• Прекращение обслуживания до ухода гостей
• Незнание ассортимента меню
• Курение сигарет во время рабочей смены без жвачки
• Неопрятный внешний вид, нарушение требований к внешнему виду и личной гигиене
• Нарушение правил поведения в зале (употребление пищи в зале, мата в речи, телефон в зале)
• Не отправленная накладная день в день"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад к штрафам", callback_data="penalties_hookah"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )