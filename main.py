import random
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, CallbackContext
from telegram.ext import Filters

# Списки с мотивирующими фразами и цитатами
MOTIVATIONAL_PHRASES = [
    "Сегодня твой день — начни его с улыбки!",
    "Ты намного сильнее, чем думаешь.",
    "Каждый маленький шаг приводит к большим результатам.",
    "Верь в себя, и всё получится!",
    "Ты способен на большее, чем представляешь.",
    "Не сдавайся, ты уже на полпути к успеху!",
    "Твои мечты стоят того, чтобы за них бороться."
]

SMART_QUOTES = [
    "Секрет перемен состоит в том, чтобы сосредоточиться на создании нового, а не на борьбе со старым. — Сократ, древнегреческий философ",
    "Успех — это способность двигаться от неудачи к неудаче, не теряя энтузиазма. — Уинстон Черчилль",
    "Единственный способ сделать что-то очень хорошо — любить то, что ты делаешь. — Стив Джобс",
    "Не ждите. Время никогда не будет подходящим. — Наполеон Хилл",
    "Ваше время ограничено, не тратьте его, живя чужой жизнью. — Стив Джобс",
    "Лучший способ предсказать будущее — создать его. — Авраам Линкольн"
]


# Функция для команды /start
def start(update: Update, context: CallbackContext) -> None:
    user = update.effective_user
    welcome_message = (
        f"Привет, {user.first_name}! 👋\n"
        "Я - бот-мотиватор! Я помогу тебе найти вдохновение и мотивацию.\n\n"
        "Вот что я могу:\n"
        "/getmotivation - получить мотивирующую фразу\n"
        "/getsmartquote - получить умную мотивирующую цитату\n\n"
        "Просто введи одну из этих команд, и я отправлю тебе что-нибудь вдохновляющее!"
    )
    update.message.reply_text(welcome_message)


# Функция для команды /getmotivation
def get_motivation(update: Update, context: CallbackContext) -> None:
    random_phrase = random.choice(MOTIVATIONAL_PHRASES)
    update.message.reply_text(random_phrase)


# Функция для команды /getsmartquote
def get_smart_quote(update: Update, context: CallbackContext) -> None:
    random_quote = random.choice(SMART_QUOTES)
    update.message.reply_text(random_quote)


# Функция для обработки любых других сообщений
def handle_other_messages(update: Update, context: CallbackContext) -> None:
    update.message.reply_text(
        "Введи /getmotivation для получения мотивирующей фразы "
        "или /getsmartquote для получения мотивирующей цитаты"
    )


def main() -> None:
    # Укажите ваш токен бота
    TOKEN = "7513760483:AAHDi06wR-SsDhHCgbUOFpzKNHYyWVy6gUk"

    # Создаем Updater и передаем ему токен
    updater = Updater(token=TOKEN, use_context=True)

    dispatcher = updater.dispatcher

    # Регистрируем обработчики команд
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("getmotivation", get_motivation))
    dispatcher.add_handler(CommandHandler("getsmartquote", get_smart_quote))

    # Регистрируем обработчик для любых других сообщений
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_other_messages))

    # Запускаем бота
    updater.start_polling()
    print("Бот запущен и работает...")
    updater.idle()


if __name__ == '__main__':
    main()

