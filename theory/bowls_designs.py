from telebot import types

def send_bowls_designs(bot, chat_id, message_id):
    text = """🔧 *Конструкции и модели чаш*

*Классические:*
• *Египтянка* - ручная работа, неровная, для ностальгии
• *Турка* - округлая форма, 15-20г табака, для невлажных табаков
• *UPG Form* - универсальная, 16-18г, популярная в России

*Специальные:*
• *Old School Phunnel* - одно отверстие, для крепких забивок
• *Alien* - 6-8г, для тестирования вкусов, соло-покуры
• *Harmony* - 15-18г, для влажных табаков, равномерный прогрев
• *Evil "Убивашка"* - 18-20г, усиливает крепость

*Современные:*
• *Силиконовая* - небьющаяся, для новичков
• *ST/Solaris* - "украинский пузач", экономичная
• *Точка/Вортекс* - улучшенная вентиляция, лучше вкусопередача

*Экзотические:*
• *Железная* - опасная, нет контроля температуры
• *Деревянная* - привкус дерева, вопросы к теплоемкости
• *Перевернутая* - неудобная конструкция"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("⬅️ Типы материалов", callback_data="bowls_materials"),
        types.InlineKeyboardButton("➡️ История и виды", callback_data="bowls_history"),
        types.InlineKeyboardButton("🔙 Назад к чашам", callback_data="bowls")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )