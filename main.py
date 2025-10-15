import telebot
from telebot import types

TOKEN = '8249367154:AAHLVvSN68AurbRQhh_SPFR0gUMVIa7IIaI'
bot = telebot.TeleBot(TOKEN)

# Главное меню (старт)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("Чувствуй и дыши", callback_data="feel_and_breathe"),
#        types.InlineKeyboardButton("Мята Platinum Часовая", callback_data="mint_platinum")
    )
    bot.send_message(
        message.chat.id,
        "Привет! Выбери действие:",
        reply_markup=markup
    )

# Обработка callback (нажатий на кнопки)
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    
    # Главное меню
    if call.data == "feel_and_breathe":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
#            types.InlineKeyboardButton("Бармен", callback_data="bartender_FAB"),
#            types.InlineKeyboardButton("Официант", callback_data="waiter_FAB"),
            types.InlineKeyboardButton("Кальянный мастер", callback_data="hookah_master_FAB"),
#            types.InlineKeyboardButton("Хостес", callback_data="hostess_FAB"),
#            types.InlineKeyboardButton("ПКМ", callback_data="pkm_FAB"),
#            types.InlineKeyboardButton("Менеджер", callback_data="manager_FAB"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Выбери профессию:",
            reply_markup=markup
        )
    
    # Обработка меню "Бармен"
#    elif call.data == "bartender_FAB":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Корпоративная культура", callback_data="bar_corporate"),
#            types.InlineKeyboardButton("Основы работы с напитками", callback_data="cocktail_basics"),
#            types.InlineKeyboardButton("Техника безопасности", callback_data="bar_safety"),
#            types.InlineKeyboardButton("Обслуживание гостей", callback_data="bar_service"),
#            types.InlineKeyboardButton("Стажировка", callback_data="bartender_internship"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_professions")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Разделы для бармена:",
#            reply_markup=markup
#        )

    # Обработка меню "Корпоративная культура"
#    elif call.data == "bar_corporate":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Неформальный регламент", callback_data="informal_regulations_bartender"),
#            types.InlineKeyboardButton("Регламент и чек-листы", callback_data="regulations_and_checklists_bartender"),
#            types.InlineKeyboardButton("История заведения", callback_data="history_of_FAB"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Корпоративная культура:",
#            reply_markup=markup
#        )

    # Обработка меню "Регламент и чек-листы"
#    elif call.data == "regulations_and_checklists_bartender":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Регламент", callback_data="regulations_bartender"),
#            types.InlineKeyboardButton("Открытие смены", callback_data="shift_start_bartender"),
#            types.InlineKeyboardButton("Закрытие смены", callback_data="shift_end_bartender"),
#            types.InlineKeyboardButton("Списания, порча, приёмка", callback_data="write-offs_damage_acceptance_bartender"),
#            types.InlineKeyboardButton("Штрафные санкции", callback_data="penalties_bartender"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bar_corporate")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Регламент и чек-листы:",
#            reply_markup=markup
#        )

    # Обработка меню "Основы работы с напитками"
#    elif call.data == "cocktail_basics":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Работа с алкоголем", callback_data="work_with_alcohol"),
#            types.InlineKeyboardButton("ТК", callback_data="bartender_TK"),
#            types.InlineKeyboardButton("Миксология", callback_data="mixology"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Основы работы с напитками:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Работа с алкоголем"
#    elif call.data == "work_with_alcohol":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Docxnbox", callback_data="docxnbox_bartender"),
#            types.InlineKeyboardButton("R-keeper", callback_data="r-keeper_bartender"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="cocktail_basics")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Работа с алкоголем:",
#            reply_markup=markup
#        )

    # Обработка меню "ТК"
#    elif call.data == "bartender_TK":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Алкогольные", callback_data="alcoholic_cocktails"),
#            types.InlineKeyboardButton("Б/А", callback_data="non-aclcoholic_cocktails"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="cocktail_basics")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="ТК:",
#            reply_markup=markup
#       )

    # Обработка меню "Алкогольные"
#    elif call.data == "alcoholic_cocktails":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Классические", callback_data="classic_alcoholic_cocktails"),
#            types.InlineKeyboardButton("Авторские", callback_data="signature_aclcoholic_cocktails"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_TK")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Алкогольные:",
#            reply_markup=markup
#        )

    # Обработка меню "Б/А"
#    elif call.data == "non-aclcoholic_cocktails":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Классические", callback_data="classic_non-alcoholic_cocktails"),
#            types.InlineKeyboardButton("Авторсикие", callback_data="signature_non-aclcoholic_cocktails"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_TK")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Б/А:",
#            reply_markup=markup
#        )

    # Обработка меню "Мискология"
#    elif call.data == "mixology":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Основы миксологии", callback_data="fundamental_mixology"),
#            types.InlineKeyboardButton("Базовые настройки", callback_data="basic_settings"),
#            types.InlineKeyboardButton("Инструменты и приготовление", callback_data="tools_and_preparation"),
#            types.InlineKeyboardButton("Презентация и фудпейринг", callback_data="presentation_and_foodpairing"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="cocktail_basics")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Работа с алкоголем:",
#            reply_markup=markup
#        )

    # Обработка меню "Техника безопасности"
#    elif call.data == "bar_safety":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Работа с оборудованием", callback_data="work_with_equipment"),
#            types.InlineKeyboardButton("Сан. нормы", callback_data="san_norms"),
#            types.InlineKeyboardButton("Хранение", callback_data="keeping"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Техника безопасности:",
#            reply_markup=markup
#        )
        
    # Обработка меню "Обслуживание гостей"
#    elif call.data == "bar_service":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Консультация по меню", callback_data="bartender_menu_consultation"),
#            types.InlineKeyboardButton("Сервис", callback_data="bartender_service"),
#            types.InlineKeyboardButton("Конфликт-ситуации", callback_data="bartender_conflict_situations"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Обслуживание гостей:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Сервис"
#    elif call.data == "bartender_service":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Формальный", callback_data="formal_bartender"),
#            types.InlineKeyboardButton("Неформальный", callback_data="informal_bartender"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bar_service")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Сервис:",
#            reply_markup=markup
#        )

    # Обработка меню "Стажировка"
#    elif call.data == "bartender_internship":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Ознакомительный день", callback_data="introductory_day_bartender"),
#            types.InlineKeyboardButton("День 1", callback_data="bartender_day1"),
#            types.InlineKeyboardButton("День 2", callback_data="bartender_day2"),
#            types.InlineKeyboardButton("День 3", callback_data="bartender_day3"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="bartender_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Стажировка:",
#            reply_markup=markup
#        )

    # Обработка меню "Официант"
#    elif call.data == "waiter_FAB":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Корпоративная культура", callback_data="waiter_corporate"),
#            types.InlineKeyboardButton("Обслуживание гостей", callback_data="guest_service"),
#            types.InlineKeyboardButton("Презентация меню", callback_data="menu_presentation"),
#            types.InlineKeyboardButton("Стажировка", callback_data="waiter_internship"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_professions")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Разделы для официанта:",
#            reply_markup=markup
#        )

    # Обработка меню "Корпоративная культура"
#    elif call.data == "waiter_corporate":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Неформальный регламент", callback_data="informal_regulations_waiter"),
#            types.InlineKeyboardButton("Регламент и чек-листы", callback_data="regulations_and_checklists_waiter"),
#            types.InlineKeyboardButton("История заведения", callback_data="history_of_FAB"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Корпоративная культура:",
#            reply_markup=markup
#        )

    # Обработка меню "Регламент и чек-листы"
#    elif call.data == "regulations_and_checklists_waiter":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Регламент", callback_data="regulations_waiter"),
#            types.InlineKeyboardButton("Открытие смены", callback_data="shift_start_waiter"),
#            types.InlineKeyboardButton("Закрытие смены", callback_data="shift_end_waiter"),
#            types.InlineKeyboardButton("Списания, порча, приёмка", callback_data="write-offs_damage_acceptance_waiter"),
#            types.InlineKeyboardButton("Штрафные санкции", callback_data="penalties_waiter"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_corporate")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Регламент и чек-листы:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Обслуживание гостей"
#    elif call.data == "guest_service":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Продажи", callback_data="sales_waiter"),
#            types.InlineKeyboardButton("Сервис", callback_data="waiter_service"),
#            types.InlineKeyboardButton("Конфликт-ситуации", callback_data="waiter_conflict_situations"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Обслуживание гостей:",
#            reply_markup=markup
#        )

    # Обработка меню "Продажи"
#    elif call.data == "sales_waiter":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Методы и техника", callback_data="waiter_methods_and_techniques"),
#            types.InlineKeyboardButton("Этапы", callback_data="waiter_stages"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="guest_service")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Продажи:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Сервис"
#    elif call.data == "waiter_service":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Формальный", callback_data="waiter_formal"),
#            types.InlineKeyboardButton("Неформальный", callback_data="waiter_informal"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="guest_service")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Сервис:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Формальный"
#    elif call.data == "waiter_formal":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("6 шагов сервиса", callback_data="6_steps_of_the_service"),
#            types.InlineKeyboardButton("7 приоритетов", callback_data="7_priorities"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_service")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Формальный:",
#            reply_markup=markup
#        )
    
    # Обработка меню "Презентация меню"
#    elif call.data == "menu_presentation":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("ТК бар", callback_data="waiter_TK_bar"),
#            types.InlineKeyboardButton("ТК кухня", callback_data="waiter_TK_kitchen"),
#            types.InlineKeyboardButton("Красочные описания бар", callback_data="colorful_descriptions_bar"),
#            types.InlineKeyboardButton("Красочные описания кухня", callback_data="colorful_descriptions_kitchen"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            #text="Презентация меню:",
#            #reply_markup=markup
#        )
    
    #Обработка меню "Стажировка"
#    elif call.data == "waiter_internship":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Ознакомительный день", callback_data="introductory_day_waiter"),
#            types.InlineKeyboardButton("День 1", callback_data="waiter_day1"),
#            types.InlineKeyboardButton("День 2", callback_data="waiter_day2"),
#            types.InlineKeyboardButton("День 3", callback_data="waiter_day3"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="waiter_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Стажировка:",
#            reply_markup=markup
#        )
    
    # Меню "Кальянный мастер"
    elif call.data == "hookah_master_FAB":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Корпоративная культура", callback_data="hookah_corporate"),
            types.InlineKeyboardButton("Работа КМ", callback_data="hookah_work"),
            types.InlineKeyboardButton("Сервис", callback_data="hookah_service"),
            types.InlineKeyboardButton("Стажировка персонала", callback_data="hookah_internship"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_professions")
        ) 
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Выбери раздел для кальянного мастера:",
            reply_markup=markup
        )
    
    # Меню "Корпоративная культура"
    elif call.data == "hookah_corporate":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Условия труда", callback_data="work_conditions"),
            types.InlineKeyboardButton("Штрафы", callback_data="penalties_hookah"),
            types.InlineKeyboardButton("Дисциплина", callback_data="discipline"),
            types.InlineKeyboardButton("Термины и определения", callback_data="terms"),
            types.InlineKeyboardButton("Техника безопасности", callback_data="safety_km"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_master_FAB")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Корпоративная культура:",
            reply_markup=markup
        )
    
    # Меню "Штрафы"
    elif call.data == "penalties_hookah":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Мелкие проступки", callback_data="minor_penalties"),
            types.InlineKeyboardButton("Средние проступки", callback_data="medium_penalties"),
            types.InlineKeyboardButton("Серьёзные проступки", callback_data="major_penalties"),
            types.InlineKeyboardButton("Опоздания", callback_data="beinglate_penalties"),
            types.InlineKeyboardButton("Увольнение", callback_data="dismissal_penalties"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_corporate")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Виды штрафов:",
            reply_markup=markup
        )
    
    # Меню "Работа КМ"
    elif call.data == "hookah_work":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Открытие смены", callback_data="shift_start"),
            types.InlineKeyboardButton("Закрытие смены", callback_data="shift_end"),
            types.InlineKeyboardButton("Чистота и порядок", callback_data="cleanliness"),
            types.InlineKeyboardButton("Скрипты продаж", callback_data="sales_scripts"),
            types.InlineKeyboardButton("Кальянная теория", callback_data="hookah_theory"),
            types.InlineKeyboardButton("Тех. карты", callback_data="tech_cards"),
#            types.InlineKeyboardButton("Постоянные гости", callback_data="regular_guests"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_master_FAB")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Работа КМ:",
            reply_markup=markup
        )
    
    # Обработка меню "Чистота и порядок"
    elif call.data == "cleanliness":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Общее понимание чистоты", callback_data="cleanliness_concept"),
#            types.InlineKeyboardButton("Ген. уборка", callback_data="deep_cleaning"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Чистота и порядок:",
            reply_markup=markup
        )

    # Обработка меню "Скрипты продаж"
    elif call.data == "sales_scripts":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Подход к гостю", callback_data="scripts_approach"),
            types.InlineKeyboardButton("Отработка возражений", callback_data="scripts_objections"),
            types.InlineKeyboardButton("Техники продаж", callback_data="scripts_techniques"),
            types.InlineKeyboardButton("Продажа фруктов", callback_data="scripts_fruits"),
            types.InlineKeyboardButton("Сервис и психология", callback_data="scripts_service"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="*Скрипты и шаблоны для продаж:*\n\nВыберите раздел:",
            reply_markup=markup,
            parse_mode='Markdown'
        )
    
    # Обработка меню "Кальянная теория"
    elif call.data == "hookah_theory":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Чаши", callback_data="bowls"),
            types.InlineKeyboardButton("Физика курения", callback_data="smoking_physics"),
            types.InlineKeyboardButton("Безаромки", callback_data="bezaromki"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Кальянная теория:",
            reply_markup=markup
        )

    # Обработка меню "Чаши"
    elif call.data == "bowls":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Физика материалов", callback_data="bowls_physics"),
            types.InlineKeyboardButton("Типы материалов", callback_data="bowls_materials"),
            types.InlineKeyboardButton("Конструкции чаш", callback_data="bowls_designs"),
            types.InlineKeyboardButton("История и виды", callback_data="bowls_history"),
            types.InlineKeyboardButton("🔙 Назад к теории", callback_data="hookah_theory")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Чаши для кальяна:",
            reply_markup=markup,
            parse_mode='Markdown'
        )
    
    # Обработка меню "Физика курения"
    elif call.data == "smoking_physics":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Температурные режимы", callback_data="temp_regimes"),
            types.InlineKeyboardButton("Устройство кальяна", callback_data="hookah_parts"),
            types.InlineKeyboardButton("Состав смеси", callback_data="mix_composition"),
            types.InlineKeyboardButton("🔙 Назад к теории", callback_data="hookah_theory")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Физика курения:",
            reply_markup=markup,
            parse_mode='Markdown'
        )
    
    # Обработка меню "Безаромки"
    elif call.data == "bezaromki":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Безаромки - Часть 1", callback_data="bezaromki_part1"),
            types.InlineKeyboardButton("Безаромки - Часть 2", callback_data="bezaromki_part2"),
            types.InlineKeyboardButton("🔙 Назад к теории", callback_data="hookah_theory")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Безаромки:",
            reply_markup=markup,
            parse_mode='Markdown'
        )

    # Обработка меню "Тех. карты" 
    elif call.data == "tech_cards":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Классика и сигарка", callback_data="classic_cigar"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_work")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Технические карты:",
            reply_markup=markup
        )
    
    # Меню "Сервис"
    elif call.data == "hookah_service":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Понятие сервиса", callback_data="service_concept"),
            types.InlineKeyboardButton("3 правила непрофессионального сервиса", callback_data="3_service_rules"),
            types.InlineKeyboardButton("Элементы сервиса", callback_data="service_elements"),
            types.InlineKeyboardButton("3 отличия грамотного КМ", callback_data="3_km_differences"),
            types.InlineKeyboardButton("10 этапов работы КМ", callback_data="10_work_stages"),
            types.InlineKeyboardButton("Нормы принятия заказа", callback_data="order_standards"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_master_FAB")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Сервис:",
            reply_markup=markup
        )
    
    # Меню "Элементы сервиса"
    elif call.data == "service_elements":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Встреча и знакомство", callback_data="service_elements1"),
            types.InlineKeyboardButton("Коммуникация и заказ", callback_data="service_elements2"),
            types.InlineKeyboardButton("Обслуживание и работа", callback_data="service_elements3"),
            types.InlineKeyboardButton("Завершение и этикет", callback_data="service_elements4"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_service")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Элементы сервиса:",
            reply_markup=markup
        )

    # Обработка меню "Нормы принятия заказа"
    elif call.data == "order_standards":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("Основные нормы", callback_data="order_norms"),
            types.InlineKeyboardButton("Дополнения", callback_data="order_additions"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_service")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Нормы принятия заказа:",
            reply_markup=markup
        )
    
    # Меню "Стажировка персонала КМ"
    elif call.data == "hookah_internship":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("День 1", callback_data="hookah_day1"),
            types.InlineKeyboardButton("День 2", callback_data="hookah_day2"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="hookah_master_FAB")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Стажировка персонала:",
            reply_markup=markup
        )
   
    # Меню "Хостес"
#    elif call.data == "hostess_FAB":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Стажировка", callback_data="hostess_internship"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_professions")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Выбери раздел для хостес:",
#            reply_markup=markup
#        )
    
    # Меню "Стажировка Хостес"
#    elif call.data == "hostess_internship":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Ознакомительный день", callback_data="introductory_day_hostess"),
#            types.InlineKeyboardButton("День 1", callback_data="hostess_day1"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="hostess_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Стажировка:",
#            reply_markup=markup
#        )
    
    # Меню "Менеджер"
#    elif call.data == "manager_FAB":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Стажировка", callback_data="manager_internship"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_professions")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Выбери раздел для менеджера:",
#            reply_markup=markup
#        )

    # Меню "Стажировка Менеджер"
#    elif call.data == "manager_internship":
#        markup = types.InlineKeyboardMarkup(row_width=1)
#        markup.add(
#            types.InlineKeyboardButton("Ознакомительный день", callback_data="introductory_day_manager"),
#            types.InlineKeyboardButton("День 1", callback_data="manager_day1"),
#            types.InlineKeyboardButton("День 2", callback_data="manager_day2"),
#            types.InlineKeyboardButton("День 3", callback_data="manager_day3"),
#            types.InlineKeyboardButton("🔙 Назад", callback_data="manager_FAB")
#        )
#        bot.edit_message_text(
#            chat_id=chat_id,
#            message_id=message_id,
#            text="Стажировка:",
#            reply_markup=markup
#        )
    
    # Обработка выбора всех тем
    elif call.data in [
        # Главное
#        "bartender_FAB","waiter_FAB",
        "hookah_master_FAB",
#        "hostess_FAB",
#        "pkm_FAB","manager_FAB",

        # Бармен
#        "bar_corporate","cocktail_basics","bar_safety","bar_service",
#        "bartender_internship",

        # Корпоративная культура
#        "informal_regulations_bartender","regulations_and_checklists_bartender",
#        "history_of_FAB",

        # Регламент и чек-листы
#        "regulations_bartender","shift_start_bartender","shift_end_bartender",
#        "write-offs_damage_acceptance_bartender","penalties_bartender",

        # Основы работы с напитками
#        "work_with_alcohol","bartender_TK","mixology",

        # Работа с алкоголем
#        "docxnbox_bartender","r-keeper_bartender",

        # ТК
#        "alcoholic_cocktails","non-aclcoholic_cocktails",

        # Алкогольные
#        "classic_alcoholic_cocktails","signature_aclcoholic_cocktails",

        # Б/А
#        "classic_non-alcoholic_cocktails","signature_non-aclcoholic_cocktails",

        # Мискология
#        "fundamental_mixology","basic_settings",
#        "tools_and_preparation","presentation_and_foodpairing",

        # Техника безопасности
#        "work_with_equipment","san_norms""keeping",

        # Обслуживание гостей
#        "bartender_menu_consultation","bartender_service",
#        "bartender_conflict_situations",

        # Сервис
#        "formal_bartender","informal_bartender",

        # Стажировка
#        "introductory_day_bartender","bartender_day1",
#        "bartender_day2","bartender_day3",

        # Официант
#        "waiter_corporate","guest_service",
#        "menu_presentation","waiter_internship",

        # Корпоративная культура
#        "informal_regulations_waiter","regulations_and_checklists_waiter",
#        "history_of_FAB",

        # Регламент и чек-листы
#        "regulations_waiter","shift_start_waiter","shift_end_waiter",
#        "write-offs_damage_acceptance_waiter","penalties_waiter",

        # Обслуживание гостей
#        "sales_waiter","waiter_service",
#        "waiter_conflict_situations",

        # Продажи
#        "waiter_methods_and_techniques","waiter_stages",

        # Сервис
#        "waiter_formal","waiter_informal",

        # Формальный
#        "6_steps_of_the_service","7_priorities",

        # Презентация 
#        "waiter_TK_bar","waiter_TK_kitchen",
#        "colorful_descriptions_bar","colorful_descriptions_kitchen",

        # Стажировка
#        "introductory_day_waiter","waiter_day1",
#        "waiter_day2","waiter_day3",

        # Кальянный мастер
        "hookah_corporate","hookah_work","hookah_service",
        "hookah_internship",
        
        # Корпоративная культура
        "work_conditions","penalties_hookah","discipline",
        "terms""safety_km",

        # Штрафы
        "minor_penalties","medium_penalties",
        "major_penalties","beinglate_penalties",
        "dismissal_penalties",

        # Работа КМ
        "shift_start","shift_end","cleanliness","sales_scripts",
        "hookah_theory","tech_cards",
#        "regular_guests",

        # Скрипты продаж
        "scripts_approach","scripts_objections","scripts_techniques"
        "scripts_fruits","scripts_service" 

        # Кальянная теория
        "bowls","smoking_physics","bezaromki",

        # Чаши
        "bowls_physics","bowls_materials","bowls_designs","bowls_history",

        # Физика курения
        "temp_regimes","hookah_parts","mix_composition",

        # Безаромки
        "bezaromki_part1", "bezaromki_part2",

        # Тех. карты 
        "classic_cigar",

        # Сервис
        "service_concept","3_service_rules","service_elements",
        "order_standards","10_work_stages","3_km_differences",

        # Элементы сервиса
        "service_elements1","service_elements2",
        "service_elements3","service_elements4",

        # Нормы принятия заказа
        "order_norms","order_additions",

        # Стажировка персонала КМ
        "hookah_day1","hookah_day2",

        # Хостес
#        "hostess_internship",

        # Стажировка Хостес
#        "introductory_day_hostess","hostess_day1",

        # Менеджер
#        "manager_internship",

        # Стажировка Менеджер
#        "introductory_day_manager","manager_day1",
#        "manager_day2","manager_day3",
        
    ]:
        # Обработчики штрафов
        from theory.scripts_approach import send_scripts_approach
        from theory.scripts_objections import send_scripts_objections
        from theory.scripts_techniques import send_scripts_techniques
        from theory.scripts_fruits import send_scripts_fruits
        from theory.scripts_service import send_scripts_service
        from theory.classic_cigar import send_classic_cigar

        from theory.bowls_physics import send_bowls_physics
        from theory.bowls_materials import send_bowls_materials
        from theory.bowls_designs import send_bowls_designs
        from theory.bowls_history import send_bowls_history
        from theory.smoking_physics_mix import send_mix_info
        from theory.smoking_physics_parts import send_parts_info
        from theory.smoking_physics_temp import send_temp_info
        from theory.bezaromki1 import send_bezaromki_part1
        from theory.bezaromki2 import send_bezaromki_part2

        from penalties.safety_km import send_safety_km
        from penalties.minor_penalties import send_minor_penalties
        from penalties.medium_penalties import send_medium_penalties
        from penalties.major_penalties import send_major_penalties
        from penalties.beinglate_penalties import send_beinglate_penalties
        from penalties.dismissal_penalties import send_dismissal_penalties

        from service.service_concept import send_service_concept
        from service.service_rules import send_service_rules
        from service.service_elements1 import send_service_elements1
        from service.service_elements2 import send_service_elements2
        from service.service_elements3 import send_service_elements3
        from service.service_elements4 import send_service_elements4
        from service.service_3_km_differences import send_3_km_differences
        from service.service_10_work_stages import send_10_work_stages
        from service.service_order_norms import send_order_norms
        from service.service_order_additions import send_order_additions

        from shifts.shift_start import send_shift_start
        from shifts.shift_end import send_shift_end

        from adaptation.day1 import send_hookah_day1
        from adaptation.day2 import send_hookah_day2
        
        # Вызываем соответствующий обработчик
        if call.data == "bezaromki_part1":
            send_bezaromki_part1(bot, chat_id, message_id)
        elif call.data == "bezaromki_part2":
            send_bezaromki_part2(bot, chat_id, message_id)
        if call.data == "temp_regimes":
            send_temp_info(bot, chat_id, message_id)
        elif call.data == "hookah_parts":
            send_parts_info(bot, chat_id, message_id)
        elif call.data == "mix_composition":
            send_mix_info(bot, chat_id, message_id)
        elif call.data == "bowls_physics":
            send_bowls_physics(bot, chat_id, message_id)
        elif call.data == "bowls_materials":
            send_bowls_materials(bot, chat_id, message_id)
        elif call.data == "bowls_designs":
            send_bowls_designs(bot, chat_id, message_id)
        elif call.data == "bowls_history":
            send_bowls_history(bot, chat_id, message_id)

        elif call.data == "scripts_approach":
            send_scripts_approach(bot, chat_id, message_id)
        elif call.data == "scripts_objections":
            send_scripts_objections(bot, chat_id, message_id)
        elif call.data == "scripts_techniques":
            send_scripts_techniques(bot, chat_id, message_id)
        elif call.data == "scripts_fruits":
            send_scripts_fruits(bot, chat_id, message_id)
        elif call.data == "scripts_service":
            send_scripts_service(bot, chat_id, message_id)

        elif call.data == "classic_cigar":
            send_classic_cigar(bot, chat_id, message_id)

        if call.data == "safety_km":
            send_safety_km(bot, chat_id, message_id)
        elif call.data == "minor_penalties":
            send_minor_penalties(bot, chat_id, message_id)
        elif call.data == "medium_penalties":
            send_medium_penalties(bot, chat_id, message_id)
        elif call.data == "major_penalties":
            send_major_penalties(bot, chat_id, message_id)
        elif call.data == "beinglate_penalties":
            send_beinglate_penalties(bot, chat_id, message_id)
        elif call.data == "dismissal_penalties":
            send_dismissal_penalties(bot, chat_id, message_id)

        if call.data == "service_concept":
            send_service_concept(bot, chat_id, message_id)
        elif call.data == "3_service_rules":
            send_service_rules(bot, chat_id, message_id)
        elif call.data == "service_elements1":            
            send_service_elements1(bot, chat_id, message_id)
        elif call.data == "service_elements2":            
            send_service_elements2(bot, chat_id, message_id)
        elif call.data == "service_elements3":          
            send_service_elements3(bot, chat_id, message_id)
        elif call.data == "service_elements4":
            send_service_elements4(bot, chat_id, message_id)
        elif call.data == "3_km_differences":
            send_3_km_differences(bot, chat_id, message_id)
        elif call.data == "10_work_stages":
            send_10_work_stages(bot, chat_id, message_id)
        elif call.data == "order_norms":
            send_order_norms(bot, chat_id, message_id)
        elif call.data == "order_additions":
            send_order_additions(bot, chat_id, message_id)

        if call.data == "shift_start":
            send_shift_start(bot, chat_id, message_id)
        elif call.data == "shift_end":
            send_shift_end(bot, chat_id, message_id)

        if call.data == "hookah_day1":
            send_hookah_day1(bot, chat_id, message_id)
        elif call.data == "hookah_day2":
            send_hookah_day2(bot, chat_id, message_id)
        
    
        
    # Возврат к списку профессий
    elif call.data == "back_to_professions":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
#            types.InlineKeyboardButton("Бармен", callback_data="bartender_FAB"),
#            types.InlineKeyboardButton("Официант", callback_data="waiter_FAB"),
            types.InlineKeyboardButton("Кальянный мастер", callback_data="hookah_master_FAB"),
#            types.InlineKeyboardButton("Хостес", callback_data="hostess_FAB"),
#            types.InlineKeyboardButton("ПКМ", callback_data="pkm_FAB"),
#            types.InlineKeyboardButton("Менеджер", callback_data="manager_FAB"),
            types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_main")
        )
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Выбери профессию:",
            reply_markup=markup
        )
    
    # Возврат в главное меню
    elif call.data == "back_to_main":
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(
            types.InlineKeyboardButton("Чувствуй и дыши", callback_data="feel_and_breathe"),
#            types.InlineKeyboardButton("Мята Platinum Часовая", callback_data="mint_platinum")
        )

        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text="Привет! Выбери действие:",
            reply_markup=markup
        )
    
    # Обработка "Мята Platinum Часовая" (можно добавить аналогично)
#    elif call.data == "mint_platinum":
#        bot.send_message(chat_id, "Вы выбрали «Мята Platinum Часовая»")

bot.polling()