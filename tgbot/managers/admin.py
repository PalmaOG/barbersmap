from telebot import types
from managers.database import DatabaseManager
from managers.keyboard import KeyboardManager
import logging
logger = logging.getLogger(__name__)


class AdminManager:

    @staticmethod
    def handle_message(bot, message):
        """Обработка текстовых команд администратора из главного меню"""
        user_id = message.from_user.id
        text = message.text.strip()

        if not DatabaseManager.is_admin(user_id):
            return

        if text == "✉️ Рассылка барберам":
            AdminManager.send_to_all_barbers(bot, message)

    @staticmethod
    def send_to_all_barbers(bot, message):
        """Обрабатывает команду рассылки и следующее сообщение"""
        user_id = message.from_user.id

        if not DatabaseManager.is_admin(user_id):
            return bot.send_message(user_id, "❌ У вас нет прав администратора")

        msg = bot.send_message(
            user_id,
            "✉️ Введите сообщение, которое будет отправлено всем барберам:",
            reply_markup=types.ForceReply()
        )
        bot.register_next_step_handler(msg, lambda m: AdminManager._process_barber_message(bot, m))

    @staticmethod
    def _process_barber_message(bot, message):
        """Отправляет сообщение всем активным барберам"""
        user_id = message.from_user.id
        text = message.text


        if not text:
            bot.send_message(admin_id, "❌ Сообщение не может быть пустым")
            return

        barbers = DatabaseManager.execute_query("SELECT user_id FROM barbers WHERE status = 'active'")

        if not barbers:
            return bot.send_message(admin_id, "❌ Нет активных барберов в базе")

        success = 0
        failed = 0

        for barber in barbers:
            try:
                bot.send_message(
                    barber[0],
                    f"✉️ Сообщение от администратора:\n\n{text}"
                )
                success += 1
            except Exception as e:
                logger.error(f"Не удалось отправить сообщение барберу {barber[0]}: {e}")
                failed += 1

        report = (
            f"📊 Результат рассылки:\n"
            f"• Успешно отправлено: {success}\n"
            f"• Не удалось отправить: {failed}\n\n"
            f"Текст сообщения:\n{text}"
        )

        bot.send_message(
            user_id,
            report,

            reply_markup=KeyboardManager.main_menu(
                active_role='admin',
                roles_count=len(DatabaseManager.get_all_roles(user_id)),
                is_admin=True
            )
        )


    @staticmethod
    def show_pending_profiles(bot, user_id, page=0, city_id=None):
        """Показывает список анкет как inline-кнопки с пагинацией"""
        if not DatabaseManager.is_admin(user_id):
            return bot.send_message(user_id, "❌ У вас нет прав администратора")

        pending_profiles = DatabaseManager.get_pending_profiles(page, city_id=city_id)
        if not pending_profiles:
            return bot.send_message(user_id, "✅ Нет анкет на рассмотрении.")

        markup = types.InlineKeyboardMarkup()
        for profile in pending_profiles:
            full_profile = DatabaseManager.get_barber_full_data_by_user_id(profile[1])
            metro_text = f" ({full_profile['metro_name']})" if full_profile and full_profile.get('metro_name') else ""

            btn_text = f"{profile[9]}{metro_text} ({profile[3]})"
            markup.add(types.InlineKeyboardButton(
                btn_text,
                callback_data=f"admin_view_profile_{profile[0]}"
            ))

        nav_buttons = []
        if page > 0:
            nav_buttons.append(types.InlineKeyboardButton(
                "⬅️ Назад",
                callback_data=f"admin_pending_prev_{page-1}_{city_id if city_id else ''}"
            ))
        if len(pending_profiles) == 10:
            nav_buttons.append(types.InlineKeyboardButton(
                "Вперёд ➡️",
                callback_data=f"admin_pending_next_{page+1}_{city_id if city_id else ''}"
            ))

        if nav_buttons:
            markup.row(*nav_buttons)

        if city_id:
            city_name = DatabaseManager.get_city_name_by_id(city_id)
            markup.add(types.InlineKeyboardButton(
                "🔙 Сбросить фильтр",
                callback_data="admin_reset_filter"
            ))
            title = f"Анкеты на модерацию в городе {city_name} (страница {page+1}):"
        else:
            markup.add(types.InlineKeyboardButton(
                "🔍 Фильтр по городу",
                callback_data="admin_filter_by_city"
            ))
            title = f"Анкеты на модерацию (страница {page+1}):"

        bot.send_message(user_id, title, reply_markup=markup)

    @staticmethod
    def ask_for_city_filter(bot, user_id):
        """Запрашивает у администратора город для фильтрации"""
        msg = bot.send_message(
            user_id,
            "🏙 Введите название города для фильтрации анкет:",
            reply_markup=types.ForceReply()
        )
        bot.register_next_step_handler(msg, lambda m: AdminManager.handle_city_filter(bot, m))

    @staticmethod
    def handle_city_filter(bot, message):
        """Обрабатывает ввод города для фильтрации"""
        user_id = message.from_user.id
        city_name = message.text.strip()

        if not city_name:
            msg = bot.send_message(
                user_id,
                "❌ Название города не может быть пустым. Попробуйте еще раз:",
                reply_markup=types.ForceReply()
            )
            bot.register_next_step_handler(msg, lambda m: AdminManager.handle_city_filter(bot, m))
            return

        city_id = DatabaseManager.get_city_id_by_name(city_name)
        if not city_id:
            bot.send_message(
                user_id,
                f"❌ Город '{city_name}' не найден",
                reply_markup=KeyboardManager.main_menu()
            )
            return

        AdminManager.show_pending_profiles(bot, user_id, city_id=city_id)

    @staticmethod
    def show_barber_details(bot, user_id, barber_id):
        """Показывает детали анкеты барбера в административном формате с добавленным описанием"""
        profile = DatabaseManager.get_barber_by_id(barber_id)
        if not profile:
            return bot.send_message(user_id, "❌ Анкета не найдена")

        full_profile = DatabaseManager.get_barber_full_data_by_user_id(profile['user_id'])
        metro_text = f"\n🚇 Метро: {full_profile['metro_name']}" if full_profile and full_profile.get('metro_name') else ""

        # Получаем описание из профиля
        description = profile.get('description', '')
        description_text = f"\n📝 Описание: {description}" if description else ""

        # Форматирование текста для опыта
        experience = profile['experience_years']
        if experience == 1:
            experience_text = "1 год"
        elif 2 <= experience <= 4:
            experience_text = f"{experience} года"
        else:
            experience_text = f"{experience} лет"

        services = DatabaseManager.get_barber_services(barber_id)
        services_text = ""
        if services:
            services_text = "\n💰 Услуги и цены:\n"
            for service in services:
                if isinstance(service, (list, tuple)) and len(service) >= 2:
                    services_text += f"• {service[0]}: {(service[1])} \n"

        status_text = "🟢 Активный" if profile['status'] == 'active' else "🔴 Скрытый"

        text = (
            f"━━━━━━━━━━━━━━━━━━\n"
            f"🆔 ID: {profile['id']}\n"
            f"👤 Барбер: {profile['first_name']}\n"
            f"📍 Город: {profile['city_name']}{metro_text}\n"
            f"💈 Опыт: {experience_text}\n"
            f"📌 Статус: {status_text}\n"
            f"{description_text}\n"  # Добавлено описание
            f"📸 Фото работ: {profile['photos_count']}\n"
            f"{services_text}"
            f"📱 Контакты:\n"
            f"  • Instagram*: {profile['instagram'] or 'нет'}\n"
            f"  • WhatsApp: {profile['whatsapp'] or 'нет'}\n"
            f"  • Telegram: {profile['telegram'] or 'нет'}\n\n\n"
	    f"*Meta Platforms Inc. признана экстремистской организацией, её деятельность запрещена на территории РФ\n"
            f"━━━━━━━━━━━━━━━━━━"
        )

        markup = types.InlineKeyboardMarkup()
        markup.row(
            types.InlineKeyboardButton("🔙 Назад к списку", callback_data="admin_show_all_barbers"),
            types.InlineKeyboardButton("❌ Удалить анкету", callback_data=f"admin_delete_barber_{barber_id}")
        )

        photos = DatabaseManager.get_barber_photos(barber_id)
        if photos:
            try:
                media = [types.InputMediaPhoto(photos[0][0], caption=text)]
                for photo in photos[1:]:
                    media.append(types.InputMediaPhoto(photo[0]))
                bot.send_media_group(user_id, media)
                bot.send_message(user_id, "Выберите действие:", reply_markup=markup)
            except Exception as e:
                logger.error(f"Error sending photos: {e}")
                bot.send_message(user_id, text, reply_markup=markup)
        else:
            bot.send_message(user_id, text, reply_markup=markup)
    @staticmethod
    def show_profile_details(bot, user_id, barber_id):
        """Показывает полную анкету с кнопками действий, включая описание"""
        profile = DatabaseManager.get_barber_by_id(barber_id)
        if not profile:
            return bot.send_message(user_id, "❌ Анкета не найдена")

        full_profile = DatabaseManager.get_barber_full_data_by_user_id(profile['user_id'])
        metro_text = f"\n🚇 Метро: {full_profile['metro_name']}" if full_profile and full_profile.get('metro_name') else ""

        # Получаем и форматируем описание
        description = profile.get('description', '')
        description_text = f"\n📝 Описание: {description}" if description else ""

        # Форматирование текста для опыта
        experience = profile['experience_years']
        if experience == 1:
            experience_text = "1 год"
        elif 2 <= experience <= 4:
            experience_text = f"{experience} года"
        else:
            experience_text = f"{experience} лет"

        services = DatabaseManager.get_barber_services(barber_id)
        services_text = ""
        if services:
            services_text = "\n💰 Услуги и цены:\n"
            for service in services:
                if isinstance(service, (list, tuple)) and len(service) >= 2:
                    services_text += f"• {service[0]}: {(service[1])} \n"

        text = (
            f"━━━━━━━━━━━━━━━━━━\n"
            f"🆔 ID: {profile['id']}\n"
            f"👤 Барбер: {profile['first_name']}\n"
            f"📍 Город: {profile['city_name']}{metro_text}\n"
            f"💈 Опыт: {experience_text}\n"
            f"{description_text}\n"  # Добавленное описание
            f"📸 Фото работ: {profile['photos_count']}\n"
            f"{services_text}"
            f"📱 Контакты:\n"
            f"  • Instagram*: {profile['instagram'] or 'нет'}\n"
            f"  • WhatsApp: {profile['whatsapp'] or 'нет'}\n"
            f"  • Telegram: {profile['telegram'] or 'нет'}\n\n\n"
	    f"*Meta Platforms Inc. признана экстремистской организацией, её деятельность запрещена на территории РФ\n"
            f"━━━━━━━━━━━━━━━━━━"
        )

        markup = types.InlineKeyboardMarkup()
        markup.row(
            types.InlineKeyboardButton("✅ Одобрить", callback_data=f"admin_approve_{barber_id}"),
            types.InlineKeyboardButton("🚫 Забанить", callback_data=f"admin_ban_{barber_id}")
        )
        markup.add(types.InlineKeyboardButton(
            "💬 Оставить комментарий",
            callback_data=f"admin_comment_{barber_id}"
        ))
        markup.add(types.InlineKeyboardButton(
            "🔙 Назад к списку",
            callback_data="admin_back_to_list"
        ))

        photos = DatabaseManager.get_barber_photos(barber_id)
        if photos:
            try:
                media = [types.InputMediaPhoto(photos[0][0], caption=text)]
                for photo in photos[1:]:
                    media.append(types.InputMediaPhoto(photo[0]))
                bot.send_media_group(user_id, media)
                bot.send_message(user_id, "Выберите действие:", reply_markup=markup)
            except Exception as e:
                logger.error(f"Ошибка отправки фото: {e}")
                bot.send_message(user_id, text, reply_markup=markup)
        else:
            bot.send_message(user_id, text, reply_markup=markup)
    @staticmethod
    def handle_comment_input(bot, message, barber_id):
        """Обрабатывает ввод комментария администратора"""
        user_id = message.from_user.id
        comment = message.text

        if not comment or len(comment.strip()) < 5:
            msg = bot.send_message(
                user_id,
                "❌ Комментарий должен содержать не менее 5 символов. Попробуйте еще раз:",
                reply_markup=types.ForceReply()
            )
            bot.register_next_step_handler(
                msg,
                lambda m: AdminManager.handle_comment_input(bot, m, barber_id)
            )
            return

        barber_user_id = DatabaseManager.get_barber_user_id(barber_id)
        if barber_user_id:
            bot.send_message(
                barber_user_id,
                f"📝 Комментарий администратора к вашей анкете:\n\n{comment}"
            )

        # Отправляем подтверждение без кнопок
        bot.send_message(
            user_id,
            "✅ Комментарий отправлен барберу",
            reply_markup=KeyboardManager.main_menu(
                active_role='admin',
                roles_count=len(DatabaseManager.get_all_roles(user_id)),
                is_admin=True
            )
        )

        # Возвращаемся к списку анкет
        AdminManager.show_pending_profiles(bot, user_id)
    @staticmethod
    def handle_callback(bot, call):
        user_id = call.from_user.id
        data = call.data

        try:
            # Обработка пагинации списка ожидающих анкет
            if data.startswith("admin_pending_prev_") or data.startswith("admin_pending_next_"):
                parts = data.split('_')
                page = int(parts[3])
                city_id = int(parts[4]) if len(parts) > 4 and parts[4] else None
                AdminManager.show_pending_profiles(bot, user_id, page, city_id)

            # Просмотр анкеты на модерации
            elif data.startswith("admin_view_profile_"):
                barber_id = int(data.split("_")[3])
                AdminManager.show_profile_details(bot, user_id, barber_id)

            # Возврат к списку ожидающих анкет
            elif data == "admin_back_to_list":
                AdminManager.show_pending_profiles(bot, user_id)

            # Одобрение анкеты
            elif data.startswith("admin_approve_"):
                barber_id = int(data.split("_")[2])
                DatabaseManager.update_barber_status(barber_id, "active")
                barber_user_id = DatabaseManager.get_barber_user_id(barber_id)
                if barber_user_id:
                    bot.send_message(barber_user_id, "🎉 Ваша анкета одобрена! Теперь вы видимы в поиске.")

                # Удаляем кнопки действий
                try:
                    bot.edit_message_reply_markup(
                        chat_id=call.message.chat.id,
                        message_id=call.message.message_id,
                        reply_markup=None
                    )
                except Exception as e:
                    logger.error(f"Ошибка при удалении кнопок: {e}")

                bot.answer_callback_query(call.id, "✅ Анкета одобрена")
                AdminManager.show_pending_profiles(bot, user_id)

            # Блокировка анкеты
            elif data.startswith("admin_ban_"):
                barber_id = int(data.split("_")[2])
                DatabaseManager.update_barber_status(barber_id, "banned")
                barber_user_id = DatabaseManager.get_barber_user_id(barber_id)
                if barber_user_id:
                    bot.send_message(barber_user_id, "❌ Ваша анкета заблокирована за нарушение правил.")

                # Удаляем кнопки действий
                try:
                    bot.edit_message_reply_markup(
                        chat_id=call.message.chat.id,
                        message_id=call.message.message_id,
                        reply_markup=None
                    )
                except Exception as e:
                    logger.error(f"Ошибка при удалении кнопок: {e}")

                bot.answer_callback_query(call.id, "🚫 Анкета заблокирована")
                AdminManager.show_pending_profiles(bot, user_id)

            # Комментарий к анкете
            elif data.startswith("admin_comment_"):
                barber_id = int(data.split("_")[2])

                # Удаляем кнопки перед запросом комментария
                try:
                    bot.edit_message_reply_markup(
                        chat_id=call.message.chat.id,
                        message_id=call.message.message_id,
                        reply_markup=None
                    )
                except Exception as e:
                    logger.error(f"Ошибка при удалении кнопок: {e}")

                msg = bot.send_message(
                    user_id,
                    "✏️ Введите ваш комментарий для барбера:",
                    reply_markup=types.ForceReply()
                )
                bot.register_next_step_handler(
                    msg,
                    lambda m: AdminManager.handle_comment_input(bot, m, barber_id)
                )
                bot.answer_callback_query(call.id, "💬 Введите комментарий")

            # Рассылка сообщений барберам
            elif data == "admin_send_to_barbers":
                AdminManager.send_to_all_barbers(bot, call.message)
                bot.answer_callback_query(call.id)

            # Фильтр по городу
            elif data == "admin_filter_by_city":
                AdminManager.ask_for_city_filter(bot, user_id)
                bot.answer_callback_query(call.id)

            # Сброс фильтра
            elif data == "admin_reset_filter":
                AdminManager.show_pending_profiles(bot, user_id)
                bot.answer_callback_query(call.id)

            # Просмотр деталей барбера
            elif data.startswith("admin_barber_detail_"):
                barber_id = int(data.split("_")[3])
                AdminManager.show_barber_details(bot, user_id, barber_id)

            # Показать всех барберов
            elif data == "admin_show_all_barbers":
                AdminManager.show_all_barbers(bot, user_id)
                bot.answer_callback_query(call.id)

            # Удаление анкеты барбера
            elif data.startswith("admin_delete_barber_"):
                barber_id = int(data.split("_")[3])
                markup = types.InlineKeyboardMarkup()
                markup.row(
                    types.InlineKeyboardButton("✅ Да, удалить", callback_data=f"admin_confirm_delete_{barber_id}"),
                    types.InlineKeyboardButton("❌ Нет, отмена", callback_data=f"admin_cancel_delete_{barber_id}")
                )
                bot.edit_message_text(
                    chat_id=call.message.chat.id,
                    message_id=call.message.message_id,
                    text=f"⚠️ Вы уверены, что хотите удалить анкету барбера {barber_id}? Это действие нельзя отменить!",
                    reply_markup=markup
                )
                bot.answer_callback_query(call.id)

            # Подтверждение удаления анкеты
            elif data.startswith("admin_confirm_delete_"):
                barber_id = int(data.split("_")[3])
                if DatabaseManager.delete_barber_completely(barber_id):
                    bot.edit_message_text(
                        chat_id=call.message.chat.id,
                        message_id=call.message.message_id,
                        text="✅ Анкета барбера успешно удалена"
                    )
                    AdminManager.show_all_barbers(bot, user_id)
                else:
                    bot.answer_callback_query(call.id, "❌ Не удалось удалить анкету")
                bot.answer_callback_query(call.id)

            # Отмена удаления анкеты
            elif data.startswith("admin_cancel_delete_"):
                barber_id = int(data.split("_")[3])
                AdminManager.show_barber_details(bot, user_id, barber_id)
                bot.answer_callback_query(call.id, "❌ Удаление отменено")

            # Скрыть анкету барбера
            elif data.startswith("admin_hide_barber_"):
                barber_id = int(data.split("_")[3])
                DatabaseManager.update_barber_status(barber_id, "hidden")
                bot.answer_callback_query(call.id, "🔴 Анкета скрыта")
                AdminManager.show_barber_details(bot, user_id, barber_id)

            # Показать анкету барбера
            elif data.startswith("admin_show_barber_"):
                barber_id = int(data.split("_")[3])
                DatabaseManager.update_barber_status(barber_id, "active")
                bot.answer_callback_query(call.id, "🟢 Анкета активирована")
                AdminManager.show_barber_details(bot, user_id, barber_id)

            # Возврат в меню
            elif data == "admin_back_to_menu":
                bot.send_message(
                    user_id,
                    "Административное меню",
                    reply_markup=KeyboardManager.admin_menu()
                )
                bot.answer_callback_query(call.id)

            # Пагинация списка барберов
            elif data.startswith("admin_barbers_prev_") or data.startswith("admin_barbers_next_"):
                parts = data.split('_')
                page = int(parts[3])
                new_message_id = AdminManager.show_all_barbers(
                    bot,
                    user_id,
                    page,
                    prev_message_id=call.message.message_id
                )
                bot.answer_callback_query(call.id)

            # Ответ на callback_query в любом случае
            bot.answer_callback_query(call.id)

        except Exception as e:
            import traceback
            logging.error(f"Error in handle_callback: {str(e)}\n{traceback.format_exc()}")

            try:
                bot.send_message(
                    user_id,
                    "❌ Произошла ошибка при обработке запроса. Пожалуйста, попробуйте снова."
                )
            except Exception as send_error:
                logging.error(f"Failed to send error message: {send_error}")

            try:
                bot.answer_callback_query(call.id, "⚠️ Ошибка обработки запроса")
            except Exception as answer_error:
                logging.error(f"Failed to answer callback: {answer_error}")

    @staticmethod
    def try_delete_message(bot, chat_id, message_id):
        """Пытается удалить сообщение, игнорирует ошибки если не удалось"""
        try:
            bot.delete_message(chat_id, message_id)
        except Exception as e:
            logger.warning(f"Не удалось удалить сообщение: {e}")
    @staticmethod
    def show_all_barbers(bot, user_id, page=0, prev_message_id=None):
        """Показывает список барберов с пагинацией и удаляет предыдущее сообщение"""
        if not DatabaseManager.is_admin(user_id):
            return bot.send_message(user_id, "❌ У вас нет прав администратора")

        # Удаляем предыдущее сообщение если указан его ID
        if prev_message_id:
            AdminManager.try_delete_message(bot, user_id, prev_message_id)

        barbers = DatabaseManager.get_all_barbers_with_status(page)
        if not barbers:
            return bot.send_message(user_id, "❌ Нет зарегистрированных барберов.")

        markup = types.InlineKeyboardMarkup()

        for barber in barbers:
            status_emoji = "🟢" if barber[5] == 'active' else "🔴"
            btn_text = f"{status_emoji} {barber[3]} ({barber[4]}) - {barber[6]} лет"
            markup.add(types.InlineKeyboardButton(
                btn_text,
                callback_data=f"admin_barber_detail_{barber[0]}"
            ))

        nav_buttons = []
        if page > 0:
            nav_buttons.append(types.InlineKeyboardButton(
                "⬅️ Назад",
                callback_data=f"admin_barbers_prev_{page-1}"
            ))

        next_barbers = DatabaseManager.get_all_barbers_with_status(page + 1)
        if next_barbers:
            nav_buttons.append(types.InlineKeyboardButton(
                "Вперёд ➡️",
                callback_data=f"admin_barbers_next_{page+1}"
            ))

        if nav_buttons:
            markup.row(*nav_buttons)

        total_barbers = DatabaseManager.get_total_barbers_count()
        current_position = f"Всего {total_barbers} "



        # Отправляем новое сообщение и сохраняем его message_id
        sent_message = bot.send_message(
            user_id,
            f"Список барберов (🟢 активные, 🔴 скрытые):\n{current_position}",
            reply_markup=markup
        )

        # Возвращаем ID нового сообщения для возможного удаления
        return sent_message.message_id

    @staticmethod
    def ask_for_new_city(bot, user_id):
        """Запрашивает у администратора название нового города"""
        msg = bot.send_message(
            user_id,
            "🏙 Введите название города для добавления:",
            reply_markup=types.ForceReply()
        )
        bot.register_next_step_handler(msg, lambda m: AdminManager.handle_new_city(bot, m))

    @staticmethod
    def ask_for_new_city(bot, user_id):
        """Запрашивает у администратора название нового города"""
        msg = bot.send_message(
            user_id,
            "🏙 Введите название города для добавления:",
            reply_markup=types.ForceReply()
        )
        bot.register_next_step_handler(msg, lambda m: AdminManager.handle_new_city(bot, m))

    @staticmethod
    def handle_new_city(bot, message):
        """Обрабатывает добавление нового города"""
        user_id = message.from_user.id
        city_name = message.text.strip()

        if not city_name:
            msg = bot.send_message(
                user_id,
                "❌ Название города не может быть пустым. Попробуйте еще раз:",
                reply_markup=types.ForceReply()
            )
            bot.register_next_step_handler(msg, lambda m: AdminManager.handle_new_city(bot, m))
            return

        if DatabaseManager.get_city_id_by_name(city_name):
            bot.send_message(
                user_id,
                f"❌ Город '{city_name}' уже существует",
                reply_markup=KeyboardManager.main_menu(
                    active_role='admin',
                    roles_count=len(DatabaseManager.get_all_roles(user_id)),
                    is_admin=True
                )
            )
            return

        if DatabaseManager.add_city(city_name):
            bot.send_message(
                user_id,
                f"✅ Город '{city_name}' успешно добавлен",
                reply_markup=KeyboardManager.main_menu(
                    active_role='admin',
                    roles_count=len(DatabaseManager.get_all_roles(user_id)),
                    is_admin=True
                )
            )
        else:
            bot.send_message(
                user_id,
                f"❌ Не удалось добавить город '{city_name}'",
                reply_markup=KeyboardManager.main_menu(
                    active_role='admin',
                    roles_count=len(DatabaseManager.get_all_roles(user_id)),
                    is_admin=True
                )
            )