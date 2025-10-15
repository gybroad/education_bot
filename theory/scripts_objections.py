from telebot import types

def send_scripts_objections(bot, chat_id, message_id):
    text = """💬 *Отработка возражений*

*Возражение:* "Не хотим фрукты, пробовали, не понравилось"
• *Вопрос:* "А что вам именно не понравилось, когда вы курили фрукт?"
• *Ответ:* "Возможно вам не так повезло с фруктом. Главное не «сколько», а "как"! Будет ярче, будет дымнее!"

*Возражение:* "Дороговато"
• *Ответ:* "Такой кальян оправдывает цену количеством табака и качеством приготовления на фрукте – неповторимое сочетание вкусов"

*Возражение:* "Мы всегда курим на чашках"
• *Ответ:* "Это заведение - лучшее место для экспериментов. Каждый мастер от 5ти лет работы. Собраны только профи. Пробуйте!"

*Ценовая ловушка:*
• "Такой микс на чаше - 2100₽, а на фрукте - 2300₽"
• Разница всего 200 рублей - гость соглашается на фрукт

*Правило LAST для конфликтов:*
1. *LISTEN* - выслушай
2. *APOLOGIZE* - извинись
3. *SOLVE* - реши проблему  
4. *THANKS* - поблагодари

*Стратегия LATTE:*
1. *Listen* - Слушайте, не прерывайте
2. *Acknowledge* - Признайте ошибку
3. *Take action* - Примите меры
4. *Thank* - Поблагодарите
5. *Encourage to return* - Поощрите возвращаться"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Подход к гостю", callback_data="scripts_approach"),
        types.InlineKeyboardButton("➡️ Техники продаж", callback_data="scripts_techniques"),
        types.InlineKeyboardButton("🔙 Назад к скриптам", callback_data="sales_scripts")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )