from telebot import types

def send_bowls_physics(bot, chat_id, message_id):
    text = """📊 *Физика материалов чаш*

*Основные характеристики:*

*Теплопроводность* - способность проводить тепло
• Чем выше пористость → тем хуже теплопроводность
• Высокопористые чаши медленно нагреваются/остывают
• Быстро впитывают мелассу и "текут"

*Теплоемкость* - способность накапливать тепло
• Высокопористые чаши плохо аккумулируют жар
• Низкопористые - быстрее нагреваются, легче регулировать температуру

*Как определить качество:*
• По весу: низкопористая чаша тяжелее
• Пористость связана с влагопоглощением"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("➡️ Типы материалов", callback_data="bowls_materials"),
        types.InlineKeyboardButton("🔙 Назад к чашам", callback_data="bowls")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )