from telebot import types

def send_3_km_differences(bot, chat_id, message_id):
    text = """🎯 *3 отличия грамотного КМ*

*1. Развитые коммуникативные навыки*
Умение вызывать положительные эмоции в момент общения. Эмпатия, улыбка, индивидуальный подход к каждому гостю.

*2. Мастерство и эрудиция*
Умение делать кальяны разной крепости, дымности, насыщенности. Знание сочетаний вкусов. Опыт пробования всех брендов на рынке.

*3. Наличие портфолио миксов*
Обширное и качественное портфолио (возможно заимствованное). Чем больше миксов - тем больше профи.

💡 *Запомните: общение, мастерство, портфолио*"""

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("🔙 Назад к сервису", callback_data="hookah_service")
    )
    
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=text,
        reply_markup=markup,
        parse_mode='Markdown'
    )