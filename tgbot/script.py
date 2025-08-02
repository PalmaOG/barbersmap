import logging
from telebot import TeleBot
from config.settings import Settings
import time

# Настройки логгирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def get_all_chat_ids(token):
    """Получаем все chat_id через getUpdates без конфликтов"""
    try:
        # Создаем ВРЕМЕННЫЙ экземпляр бота для рассылки
        temp_bot = TeleBot(token)

        # Получаем обновления (лимит = 1000 последних сообщений)
        updates = temp_bot.get_updates(limit=1000, offset=-1, timeout=10)
        chat_ids = set()

        for update in updates:
            if update.message:
                chat_ids.add(update.message.chat.id)
            elif update.callback_query:
                chat_ids.add(update.callback_query.message.chat.id)

        return list(chat_ids)

    except Exception as e:
        logger.error(f"Ошибка при получении chat_id: {e}")
        return []

def send_broadcast(token, message_text):
    """Отправляет рассылку через отдельный экземпляр бота"""
    chat_ids = get_all_chat_ids(token)

    if not chat_ids:
        logger.error("Не найдено пользователей для рассылки")
        return

    logger.info(f"Начало рассылки для {len(chat_ids)} пользователей")

    temp_bot = TeleBot(token)
    success = 0
    failed = 0

    for chat_id in chat_ids:
        try:
            temp_bot.send_message(chat_id, message_text)
            success += 1
            logger.info(f"Отправлено пользователю {chat_id}")
        except Exception as e:
            failed += 1
            logger.error(f"Ошибка для {chat_id}: {e}")

        time.sleep(0.3)  # Задержка против лимитов API

    logger.info(f"Итог: Успешно {success}, Ошибки {failed}")

if __name__ == "__main__":
    message = input("Введите текст рассылки:\n")

    if message.lower() in ('stop', 'отмена'):
        print("Отменено")
    else:
        send_broadcast(Settings.BOT_TOKEN, message)