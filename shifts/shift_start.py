from telebot import types

def send_shift_start(bot, chat_id, message_id):
    text = """🔓 **Открытие смены:**

1. Включение всего освещения
2. Включение печи (если не включилась автоматически)
3. Заполнение углей в овен
4. Включение всех кондиционеров (при необходимости) и вытяжки
5. Включение музыки
6. Общая проверка чистоты заведения
7. Вынос столбиков на улицу
8. Включение вентиляции"""

    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work"))
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )