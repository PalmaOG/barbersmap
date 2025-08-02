from telebot import types
from managers.database import DatabaseManager
from managers.keyboard import KeyboardManager


def plural_years(n):
    n = abs(n)
    if n % 10 == 1 and n % 100 != 11:
        return "год"
    elif 2 <= n % 10 <= 4 and not (12 <= n % 100 <= 14):
        return "года"
    else:
        return "лет"


def plural_reviews(n):
    n = abs(n)
    if n % 10 == 1 and n % 100 != 11:
        return "оценка"
    elif 2 <= n % 10 <= 4 and not (12 <= n % 100 <= 14):
        return "оценки"
    else:
        return "оценок"


class ClientManager:
    @staticmethod
    def show_main_menu(bot, user_id):
        roles = DatabaseManager.get_all_roles(user_id)
        active_role = DatabaseManager.get_active_role(user_id)
        is_admin = DatabaseManager.is_admin(user_id)
        is_barber_filled = DatabaseManager.barber_exists(user_id) if active_role == 'barber' else False

        markup = KeyboardManager.main_menu(
            active_role,
            len(roles),
            is_admin,
            is_barber_filled,
            user_id
        )
        bot.send_message(user_id, "Выберите действие:", reply_markup=markup)

    @staticmethod
    def ask_city(user_id, bot):
        msg = bot.send_message(
            user_id,
            "📍 В каком городе вы хотите искать барбера?",
            reply_markup=types.ReplyKeyboardMarkup(
                resize_keyboard=True
            ).add(types.KeyboardButton("❌ Отмена"))
        )
        bot.register_next_step_handler(msg, ClientManager.handle_city_input, bot)

    @staticmethod
    def handle_city_input(message, bot):
        user_id = message.from_user.id

        if message.text == "❌ Отмена":
            ClientManager.show_main_menu(bot, user_id)
            return

        city_name = message.text.strip()
        city_id = DatabaseManager.get_city_id_by_name(city_name)

        if not city_id:
            msg = bot.send_message(
                user_id,
                f"❌ Город '{city_name}' не найден. Попробуйте ещё раз:",
                reply_markup=types.ReplyKeyboardMarkup(
                    resize_keyboard=True
                ).add(types.KeyboardButton("❌ Отмена"))
            )
            bot.register_next_step_handler(msg, ClientManager.handle_city_input, bot)
            return

        DatabaseManager.save_user_city_selection(user_id, city_id)
        ClientManager.show_active_barbers(bot, user_id, city_id=city_id)

    @staticmethod
    def show_active_barbers(bot, user_id, page=0, city_id=None):
        barbers = DatabaseManager.get_active_barbers(page, city_id=city_id)

        if not barbers:
            bot.send_message(
                user_id,
                "❌ Нет доступных барберов, попробуйте выбрать другой город",
                reply_markup=KeyboardManager.main_menu(
                    DatabaseManager.get_active_role(user_id),
                    len(DatabaseManager.get_all_roles(user_id)),
                    DatabaseManager.is_admin(user_id),
                    DatabaseManager.barber_exists(user_id) if DatabaseManager.get_active_role(user_id) == 'barber' else False,
                    user_id
                )
            )
            return

        markup = types.InlineKeyboardMarkup()

        for index, barber in enumerate(barbers):
            btn_text = f"{barber[9]} ({barber[3]})"
            markup.add(types.InlineKeyboardButton(
                btn_text,
                callback_data=f"client_showbarber_{barber[0]}_{index}_{page}_{city_id if city_id else ''}"
            ))

        nav_buttons = []
        if page > 0:
            nav_buttons.append(types.InlineKeyboardButton(
                "⬅️ Назад",
                callback_data=f"client_prev_{page-1}_{city_id if city_id else ''}"
            ))
        if len(barbers) == 10:
            nav_buttons.append(types.InlineKeyboardButton(
                "Вперёд ➡️",
                callback_data=f"client_next_{page+1}_{city_id if city_id else ''}"
            ))

        if nav_buttons:
            markup.row(*nav_buttons)

        markup.add(types.InlineKeyboardButton(
            "⭐ Избранное",
            callback_data="client_show_favorites"
        ))

        markup.add(types.InlineKeyboardButton(
            "🔙 В главное меню",
            callback_data="client_back_to_menu"
        ))

        bot.send_message(
            user_id,
            f"🔍 Доступные барберы (страница {page+1}):",
            reply_markup=markup
        )

    @staticmethod
    def show_barber_profile(bot, user_id, barber_id, current_index=0, total_barbers=0, page=0, city_id=None, prev_messages=None):
        """Показывает профиль барбера, удаляя предыдущие сообщения с фото"""
        if prev_messages is None:
            prev_messages = []

        # Удаляем предыдущие сообщения с фото
        for msg_id in prev_messages:
            try:
                bot.delete_message(user_id, msg_id)
            except Exception as e:
                print(f"Не удалось удалить сообщение: {e}")

        profile = DatabaseManager.get_barber_by_id(barber_id)
        avg_rating, rating_count = DatabaseManager.get_barber_average_rating(barber_id)
        rating_text = f"⭐️ Рейтинг: {avg_rating or 'нет оценок'} ({rating_count} {plural_reviews(rating_count)})\n" if rating_count else "⭐️ Рейтинг: нет оценок\n"

        if profile:
            full_profile = DatabaseManager.get_barber_full_data_by_user_id(profile['user_id'])
            metro_text = f"\n    🚇 Метро: {full_profile['metro_name']}" if full_profile and full_profile.get('metro_name') else ""

            is_favorite = DatabaseManager.is_barber_favorite(user_id, barber_id)

            services = DatabaseManager.get_barber_services(barber_id)
            services_text = "\n💰 Услуги и цены:\n" + "\n".join(
                [f"• {s[0]}: {s[1]} " for s in services]
            ) if services else ""

            description = profile.get('description', '')
            description_text = f"\n📝 Описание: {description}" if description else ""

            years = profile.get('experience_years', 0)
            years_text = f"{years} {plural_years(years)}"

            text = f"""━━━━━━━━━━━━━━━━━━
👤 Барбер: {profile['first_name']}
📍 Город: {profile['city_name']} {metro_text}
💈 Опыт: {years_text}
{description_text}

{services_text}
━━━━━━━━━━━━━━━━━━"""

            markup = types.InlineKeyboardMarkup(row_width=2)

            # Кнопки навигации между барберами
            nav_buttons = []
            if current_index > 0:
                nav_buttons.append(types.InlineKeyboardButton(
                    "⬅️ Предыдущий",
                    callback_data=f"client_prev_barber_{current_index-1}_{page}_{city_id if city_id else ''}"
                ))
            if current_index < total_barbers - 1:
                nav_buttons.append(types.InlineKeyboardButton(
                    "Следующий ➡️",
                    callback_data=f"client_next_barber_{current_index+1}_{page}_{city_id if city_id else ''}"
                ))

            if nav_buttons:
                markup.row(*nav_buttons)

            # Основные кнопки
            markup.add(
                types.InlineKeyboardButton(
                    "📝 Записаться",
                    callback_data=f"client_book_{barber_id}"
                ),
                types.InlineKeyboardButton(
                    "⭐ Удалить из избранного" if is_favorite else "⭐ Добавить в избранное",
                    callback_data=f"client_toggle_favorite_{barber_id}"
                )
            )
            markup.add(types.InlineKeyboardButton(
                "🔙 Назад к списку",
                callback_data=f"client_back_to_list_{page}_{city_id if city_id else ''}"
            ))
            markup.add(types.InlineKeyboardButton(
                "🏠 В главное меню",
                callback_data="client_back_to_menu"
            ))

            photos = DatabaseManager.get_barber_photos(profile['id'])
            message_ids = []

            if photos:
                try:
                    media = []
                    for idx, photo in enumerate(photos):
                        if idx == 0:
                            media.append(types.InputMediaPhoto(photo[0], caption=text))
                        else:
                            media.append(types.InputMediaPhoto(photo[0]))

                    # Отправляем медиагруппу и сохраняем ID сообщений
                    sent_messages = bot.send_media_group(user_id, media)
                    message_ids.extend([msg.message_id for msg in sent_messages])

                    # Отправляем сообщение с кнопками
                    msg = bot.send_message(user_id, "Выберите действие:", reply_markup=markup)
                    message_ids.append(msg.message_id)

                    return message_ids
                except Exception as e:
                    print(f"Ошибка при отправке медиагруппы: {e}")
                    # Если не удалось отправить медиагруппу, отправляем текстовое сообщение
                    msg = bot.send_message(user_id, text, reply_markup=markup)
                    message_ids.append(msg.message_id)
                    return message_ids
            else:
                msg = bot.send_message(user_id, text, reply_markup=markup)
                message_ids.append(msg.message_id)
                return message_ids
        else:
            msg = bot.send_message(user_id, "❌ Анкета не найдена.")
            return [msg.message_id] if msg else []

    @staticmethod
    def show_favorite_barbers(bot, user_id):
        favorites = DatabaseManager.get_favorite_barbers(user_id)

        if not favorites:
            bot.send_message(
                user_id,
                "⭐ У вас пока нет избранных барберов.",
                reply_markup=KeyboardManager.main_menu(
                    DatabaseManager.get_active_role(user_id),
                    len(DatabaseManager.get_all_roles(user_id)),
                    DatabaseManager.is_admin(user_id),
                    False,
                    user_id
                )
            )
            return

        markup = types.InlineKeyboardMarkup()

        for index, barber in enumerate(favorites):
            btn_text = f"{barber['first_name']} ({barber['city_name']})"
            markup.add(types.InlineKeyboardButton(
                btn_text,
                callback_data=f"client_show_favorite_{barber['id']}_{index}"
            ))

        markup.add(types.InlineKeyboardButton(
            "🔙 В главное меню",
            callback_data="client_back_to_menu"
        ))

        bot.send_message(
            user_id,
            "⭐ Ваши избранные барберы:",
            reply_markup=markup
        )

    @staticmethod
    def show_favorite_barber_profile(bot, user_id, barber_id, current_index=0, prev_messages=None):
        """Показывает профиль избранного барбера с навигацией только по избранным"""
        if prev_messages is None:
            prev_messages = []

        # Удаляем предыдущие сообщения с фото
        for msg_id in prev_messages:
            try:
                bot.delete_message(user_id, msg_id)
            except Exception as e:
                print(f"Не удалось удалить сообщение: {e}")

        favorites = DatabaseManager.get_favorite_barbers(user_id)
        if not favorites or current_index >= len(favorites):
            bot.send_message(user_id, "❌ Барбер не найден в избранном")
            return []

        barber = favorites[current_index]
        if str(barber['id']) != str(barber_id):
            # Находим правильный индекс, если барбер не соответствует текущему индексу
            for i, fav in enumerate(favorites):
                if str(fav['id']) == str(barber_id):
                    current_index = i
                    barber = fav
                    break

        avg_rating, rating_count = DatabaseManager.get_barber_average_rating(barber['id'])
        rating_text = f"⭐️ Рейтинг: {avg_rating or 'нет оценок'} ({rating_count} {plural_reviews(rating_count)})\n" if rating_count else "⭐️ Рейтинг: нет оценок\n"

        full_profile = DatabaseManager.get_barber_full_data_by_user_id(barber['user_id'])
        metro_text = f"\n    🚇 Метро: {full_profile['metro_name']}" if full_profile and full_profile.get('metro_name') else ""

        services = DatabaseManager.get_barber_services(barber['id'])
        services_text = "\n💰 Услуги и цены:\n" + "\n".join(
            [f"• {s[0]}: {s[1]} " for s in services]
        ) if services else ""

        description = barber.get('description', '')
        description_text = f"\n📝 Описание: {description}" if description else ""

        years = barber.get('experience_years', 0)
        years_text = f"{years} {plural_years(years)}"

        text = f"""━━━━━━━━━━━━━━━━━━
    👤 Барбер: {barber['first_name']}
    📍 Город: {barber['city_name']}{metro_text}
    💈 Опыт: {years_text}
    {description_text}
    
    {services_text}
    ━━━━━━━━━━━━━━━━━━"""

        markup = types.InlineKeyboardMarkup(row_width=2)

        # Кнопки навигации между избранными барберами
        nav_buttons = []
        if current_index > 0:
            nav_buttons.append(types.InlineKeyboardButton(
                "⬅️ Предыдущий",
                callback_data=f"client_prev_favorite_{favorites[current_index-1]['id']}_{current_index-1}"
            ))
        if current_index < len(favorites) - 1:
            nav_buttons.append(types.InlineKeyboardButton(
                "Следующий ➡️",
                callback_data=f"client_next_favorite_{favorites[current_index+1]['id']}_{current_index+1}"
            ))

        if nav_buttons:
            markup.row(*nav_buttons)

        # Основные кнопки
        markup.add(
            types.InlineKeyboardButton(
                "📝 Записаться",
                callback_data=f"client_book_{barber['id']}"
            ),
            types.InlineKeyboardButton(
                "⭐ Удалить из избранного",
                callback_data=f"client_toggle_favorite_{barber['id']}"
            )
        )
        markup.add(types.InlineKeyboardButton(
            "🔙 Назад к списку",
            callback_data="client_show_favorites"
        ))
        markup.add(types.InlineKeyboardButton(
            "🏠 В главное меню",
            callback_data="client_back_to_menu"
        ))

        photos = DatabaseManager.get_barber_photos(barber['id'])
        message_ids = []

        if photos:
            try:
                media = []
                for idx, photo in enumerate(photos):
                    if idx == 0:
                        media.append(types.InputMediaPhoto(photo[0], caption=text))
                    else:
                        media.append(types.InputMediaPhoto(photo[0]))

                sent_messages = bot.send_media_group(user_id, media)
                message_ids.extend([msg.message_id for msg in sent_messages])

                msg = bot.send_message(user_id, "Выберите действие:", reply_markup=markup)
                message_ids.append(msg.message_id)
            except Exception as e:
                print(f"Ошибка при отправке медиагруппы: {e}")
                msg = bot.send_message(user_id, text, reply_markup=markup)
                message_ids.append(msg.message_id)
        else:
            msg = bot.send_message(user_id, text, reply_markup=markup)
            message_ids.append(msg.message_id)

        return message_ids


def register_client_handlers(bot):
    # Словарь для хранения ID последних сообщений с анкетами для каждого пользователя
    user_last_messages = {}
    @bot.message_handler (func=lambda msg:msg.text == "⭐ Избранное")
    def handle_favorites(message):
        ClientManager.show_favorite_barbers(bot, message.from_user.id)

    @bot.callback_query_handler(func=lambda call: call.data.startswith("client_"))
    def handle_client_barber_callback(call):
        user_id = call.from_user.id
        data = call.data
        parts = data.split('_')

        try:
            # Получаем сохраненные ID сообщений для этого пользователя
            prev_messages = user_last_messages.get(user_id, [])

            # Функция для удаления предыдущих сообщений с анкетами
            def delete_prev_messages():
                nonlocal prev_messages
                messages_to_delete = prev_messages.copy()
                for msg_id in messages_to_delete:
                    try:
                        bot.delete_message(user_id, msg_id)
                        if msg_id in prev_messages:
                            prev_messages.remove(msg_id)
                    except Exception as e:
                        print(f"Не удалось удалить сообщение {msg_id}: {e}")
                user_last_messages[user_id] = []

            # Обработка возврата в главное меню
            if data == "client_back_to_menu":
                delete_prev_messages()
                ClientManager.show_main_menu(bot, user_id)
                bot.answer_callback_query(call.id)
                return

            # Обработка показа избранных барберов
            if data == "client_show_favorites":
                delete_prev_messages()
                ClientManager.show_favorite_barbers(bot, user_id)
                bot.answer_callback_query(call.id)
                return

            # Обработка показа конкретного избранного барбера
            if data.startswith("client_show_favorite_"):
                delete_prev_messages()
                if len(parts) >= 4:
                    try:
                        barber_id = int(parts[3])
                        current_index = int(parts[4]) if len(parts) >= 5 else 0
                        new_message_ids = ClientManager.show_favorite_barber_profile(
                            bot, user_id, barber_id, current_index, prev_messages
                        )
                        if new_message_ids:
                            user_last_messages[user_id] = new_message_ids
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка разбора callback для избранного: {e}")
                        bot.answer_callback_query(call.id, "❌ Ошибка загрузки избранного")
                bot.answer_callback_query(call.id)
                return

            # Обработка навигации по избранным
            if data.startswith("client_prev_favorite_") or data.startswith("client_next_favorite_"):
                if len(parts) >= 4:
                    try:
                        barber_id = int(parts[3])
                        current_index = int(parts[4]) if len(parts) >= 5 else 0
                        new_message_ids = ClientManager.show_favorite_barber_profile(
                            bot, user_id, barber_id, current_index, prev_messages
                        )
                        if new_message_ids:
                            user_last_messages[user_id] = new_message_ids
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка навигации по избранным: {e}")
                        bot.answer_callback_query(call.id, "❌ Ошибка навигации")
                bot.answer_callback_query(call.id)
                return

            # Обработка добавления/удаления из избранного
            if data.startswith("client_toggle_favorite_"):
                try:
                    if len(parts) >= 4:
                        barber_id = int(parts[3])
                        was_favorite = DatabaseManager.is_barber_favorite(user_id, barber_id)
                        success = DatabaseManager.toggle_favorite(user_id, barber_id)

                        if success:
                            action = "удален из избранного" if was_favorite else "добавлен в избранное"
                            bot.answer_callback_query(
                                call.id,
                                f"✅ Барбер {action}",
                                show_alert=False
                            )

                            # Обновляем только нужную кнопку
                            try:
                                markup = call.message.reply_markup
                                new_markup = types.InlineKeyboardMarkup()

                                for row in markup.keyboard:
                                    new_row = []
                                    for button in row:
                                        if button.callback_data and button.callback_data.startswith("client_toggle_favorite_"):
                                            new_text = "⭐ Удалить из избранного" if not was_favorite else "⭐ Добавить в избранное"
                                            new_button = types.InlineKeyboardButton(
                                                text=new_text,
                                                callback_data=button.callback_data
                                            )
                                            new_row.append(new_button)
                                        else:
                                            new_row.append(button)
                                    new_markup.row(*new_row)

                                bot.edit_message_reply_markup(
                                    chat_id=call.message.chat.id,
                                    message_id=call.message.message_id,
                                    reply_markup=new_markup
                                )
                            except Exception as e:
                                print(f"Ошибка обновления кнопки избранного: {e}")
                        else:
                            bot.answer_callback_query(call.id, "❌ Ошибка изменения избранного")
                    else:
                        bot.answer_callback_query(call.id, "❌ Неверный формат запроса")
                except ValueError as e:
                    print(f"Ошибка разбора ID барбера: {e}")
                    bot.answer_callback_query(call.id, "❌ Ошибка обработки запроса")
                except Exception as e:
                    print(f"Общая ошибка при обработке избранного: {e}")
                    bot.answer_callback_query(call.id, "❌ Произошла ошибка")
                return

            # Обработка показа профиля барбера
            if data.startswith("client_showbarber_"):
                delete_prev_messages()
                if len(parts) >= 5:
                    try:
                        barber_id = int(parts[2])
                        current_index = int(parts[3])
                        page = int(parts[4])
                        city_id = int(parts[5]) if len(parts) >= 6 and parts[5].isdigit() else None

                        barbers = DatabaseManager.get_active_barbers(page, city_id=city_id)
                        if barbers:
                            total_barbers = len(barbers)
                            for i, barber in enumerate(barbers):
                                if barber[0] == barber_id:
                                    current_index = i
                                    break

                            new_message_ids = ClientManager.show_barber_profile(
                                bot, user_id, barber_id, current_index,
                                total_barbers, page, city_id, prev_messages
                            )
                            if new_message_ids:
                                user_last_messages[user_id] = new_message_ids
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка показа барбера: {e}")
                        bot.answer_callback_query(call.id, "❌ Ошибка загрузки профиля")
                bot.answer_callback_query(call.id)
                return

            # Обработка навигации по барберам
            if data.startswith("client_prev_barber_") or data.startswith("client_next_barber_"):
                if len(parts) >= 5:
                    try:
                        current_index = int(parts[3])
                        page = int(parts[4])
                        city_id = int(parts[5]) if len(parts) >= 6 and parts[5].isdigit() else None

                        barbers = DatabaseManager.get_active_barbers(page, city_id=city_id)
                        if barbers and 0 <= current_index < len(barbers):
                            new_message_ids = ClientManager.show_barber_profile(
                                bot, user_id, barbers[current_index][0],
                                current_index, len(barbers), page, city_id, prev_messages
                            )
                            if new_message_ids:
                                user_last_messages[user_id] = new_message_ids
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка навигации по барберам: {e}")
                bot.answer_callback_query(call.id)
                return

            # Обработка пагинации списка барберов
            if data.startswith("client_prev_") or data.startswith("client_next_"):
                delete_prev_messages()
                if len(parts) >= 3:
                    try:
                        page = int(parts[2])
                        city_id = int(parts[3]) if len(parts) >= 4 and parts[3].isdigit() else None
                        ClientManager.show_active_barbers(bot, user_id, page=page, city_id=city_id)
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка пагинации: {e}")
                bot.answer_callback_query(call.id)
                return

            # Обработка возврата к списку барберов
            if data.startswith("client_back_to_list_"):
                delete_prev_messages()
                if len(parts) >= 3:
                    try:
                        page = int(parts[2])
                        city_id = int(parts[3]) if len(parts) >= 4 and parts[3].isdigit() else None
                        ClientManager.show_active_barbers(bot, user_id, page=page, city_id=city_id)
                    except (IndexError, ValueError) as e:
                        print(f"Ошибка возврата к списку: {e}")
                bot.answer_callback_query(call.id)
                return

            # Обработка записи к барберу
            if data.startswith("client_book_"):
                delete_prev_messages()
                if len(parts) >= 3:
                    try:
                        barber_id = int(parts[2])
                        profile = DatabaseManager.get_barber_by_id(barber_id)

                        if profile:
                            contacts_text = f"""📱 Контакты барбера:
    • Instagram*: {profile['instagram'] or 'не указан'}
    • WhatsApp: {profile['whatsapp'] or 'не указан'}
    • Telegram: {profile['telegram'] or 'не указан'}
    
    Свяжитесь с барбером для записи!
    
    *Meta Platforms Inc. признана экстремистской организацией, её деятельность запрещена на территории РФ\n"""

                            markup = types.InlineKeyboardMarkup()
                            markup.add(types.InlineKeyboardButton(
                                "🔙 Назад к анкете",
                                callback_data=f"client_showbarber_{barber_id}_0_0_{profile.get('city_id', '')}"
                            ))

                            bot.send_message(
                                user_id,
                                contacts_text,
                                reply_markup=markup
                            )
                        else:
                            bot.send_message(user_id, "❌ Барбер не найден")
                    except ValueError as e:
                        print(f"Ошибка записи: {e}")
                        bot.send_message(user_id, "❌ Ошибка обработки запроса")
                bot.answer_callback_query(call.id)
                return

        except Exception as e:
            print(f"Критическая ошибка в обработчике callback: {e}")
            try:
                bot.answer_callback_query(call.id, "❌ Произошла ошибка")
            except:
                pass
            ClientManager.show_main_menu(bot, user_id)

    @bot.callback_query_handler(func=lambda call: call.data == "client_back_to_search")
    def handle_back_to_search(call):
        user_id = call.from_user.id
        # Удаляем предыдущие сообщения с анкетами
        prev_messages = user_last_messages.get(user_id, [])
        for msg_id in prev_messages:
            try:
                bot.delete_message(user_id, msg_id)
            except:
                pass
        user_last_messages[user_id] = []

        city_id = DatabaseManager.get_user_city_selection(user_id)
        ClientManager.show_active_barbers(bot, user_id, city_id=city_id)
        bot.answer_callback_query(call.id)