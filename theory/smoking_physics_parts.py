from telebot import types

def send_parts_info(bot, chat_id, message_id):
    text = """⚙️ *Устройство кальяна:*

1. *Коннектор* - металлический, соединяет чашу с шахтой
2. *Блюдце* - подставка для углей, щипцов
3. *Основная шахта* - проводник пара, радиатор охлаждения
4. *Основание* - соединительный узел с клапаном и портом
5. *Клапан продува* - удаляет избыточный дым
6. *Порт для шланга* - соединение шланга с основанием
7. *Погружная шахта* - направляет дым через воду
8. *Диффузор* - смягчает курение, уменьшает сопротивление
9. *Колба* - стеклянная емкость для жидкости-охладителя
10. *Коннектор для шланга* - обеспечивает герметичность
11. *Шланг* - проводник пара в легкие
12. *Мундштук* - конечный элемент, влияет на тягу"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Температурные режимы", callback_data="temp_regimes"),
        types.InlineKeyboardButton("➡️ Состав смеси", callback_data="mix_composition"),
        types.InlineKeyboardButton("🔙 Назад к физике", callback_data="smoking_physics")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )