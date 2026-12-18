# Данное Свободное Программное Обеспечение распространяется по лицензии AGPL-3.0-only или AGPL-3.0-or-later
# Вы имеете право копировать, изменять, распространять, взимать плату за физический акт передачи копии, и вы можете по своему усмотрению предлагать гарантийную защиту в обмен на плату
# ДЛЯ ИСПОЛЬЗОВАНИЯ ДАННОГО СВОБОДНОГО ПРОГРАММНОГО ОБЕСПЕЧЕНИЯ, ВАМ НЕ ТРЕБУЕТСЯ ПРИНЯТИЕ ЛИЦЕНЗИИ GNU AGPL v3.0 или более поздней версии
# В СЛУЧАЕ РАСПРОСТРАНЕНИЯ ОРИГИНАЛЬНОЙ ПРОГРАММЫ И/ИЛИ МОДЕРНИЗИРОВАННОЙ ВЕРСИИ И/ИЛИ ИСПОЛЬЗОВАНИЕ ИСХОДНИКОВ В СВОЕЙ ПРОГРАММЕ, ВЫ ОБЯЗАНЫ ЗАДОКУМЕНТИРОВАТЬ ВСЕ ИЗМЕНЕНИЯ В КОДЕ И ПРЕДОСТАВИТЬ ПОЛЬЗОВАТЕЛЯМ ВОЗМОЖНОСТЬ ПОЛУЧИТЬ ИСХОДНИКИ ВАШЕЙ КОПИИ ПРОГРАММЫ, А ТАКЖЕ УКАЗАТЬ АВТОРСТВО ДАННОГО ПРОГРАММНОГО ОБЕСПЕЧЕНИЯ
# ПРИ РАСПРОСТРАНЕНИИ ПРОГРАММЫ И/ИЛИ ПРЕДОСТАВЛЕНИИ ДОСТУПА К НЕЙ ЧЕРЕЗ СЕТЕВОЙ ИНТЕРФЕЙС, ВЫ ОБЯЗАНЫ ПРЕДОСТАВИТЬ ВСЕ ТЕ ЖЕ ПРАВА ПОЛЬЗОВАТЕЛЮ ЧТО И МЫ ВАМ, А ТАКЖЕ ЛИЦЕНЗИЮ AGPL v3 И ДОСТУП К ИСХОДНОМУ КОДУ
# Прочитать полную версию лицензии вы можете по ссылке Фонда Свободного Программного Обеспечения - https://www.gnu.org/licenses/agpl-3.0.html
# Или в файле COPYING.txt в репозитории или архиве
# Copyleft 🄯 NEO Organization, Departament K 2026
# Coded by AnonimNEO (GitHub)

from config import CURRENT_LOCALIZATION
copyleft_years = "2026"

localizations = {
    # Русский Язык
    "ru": {
        "help_text":  """Общие команды:
        /help - Показать эту справку
        /status - Статус бота
        /data - Информация о пользователе
        /about - Информация о боте
        /report [текст] - Сообщить модераторам о проблеме

        Команды модератора:
        /rep @user [points] - Добавить репутацию пользователю
        /minus_rep @user [points] - Снизить репутацию пользователю
        /mute @user [minutes] - Заглушить пользователя
        /unmute @user - Размутить пользователя
        /ban @user - Забанить пользователя
        /unban @user - Разбанить пользователя
        /clear @user [points] - Очистить нарушения пользователя
        /reload - Перезагрузить базы данных
        /cache_media [опционально аргумент all] - кеширование медиа""",
        "bot_status": "📊 Статус бота",
        "bot_active": "✅ Бот активен",
        "total_users": "👥 Всего пользователей",
        "debug_mode": "🛡️ Режим отладки",
        "debug_mode_text": "🗒 Режим отладки для текста",
        "debug_mode_jokes": "🤣 Режим отладки для шуток",
        "loging": "📝 Логирование",
        "on": "Включен",
        "off": "Отключен",
        "bot_name": 'Бот "Защита чата - NEO Organization" v',
        "about_bot_text": f"""
        Свободный бот модератор для защиты чата распространяющийся по лицензии AGPL
        Created by NEO Organization
        Powered by Departament K
        Coded by AnonimNEO (Guthub or Codeberg)

        Особые благодарности:
        -Помошь в тестировании:
        --Алексик

        NEO Organization - Copyleft {copyleft_years}""",
        "bot_rules": """В чатах NEO Organization запрещается:
        1) Обсуждение политики
        2) Маты, оскорбления, угрозы и т.п
        3) Спам, DDoS, фишинг, скам, реклама и т.п

        Администрация (далее модераторы) данной группы имеют право:
        1) Редактировать правила группы, а также настройки автоматической системы модерации (далее бот) на своё усмотрение. (При изменениях вы будете оповещены в самой группе ботом или модерацией).
        2) Корректировать решения бота, а также мутить, банить и т.д на своё усмотрение.
        3) В случае форс-мажоров все выше перечисленные правила и права могут не соблюдаться модераторами, а также возможен "блэкаут" (временная блокировка) группы для устранения угроз и восстановление работоспособности бота и группы.

        За не соблюдение правил в конечном итоге вы можете быть заблокированы во всех группах NEO Organization, а также добавлены в соответствующую общественную базу ботов или не адекватных пользователей.

        В случае ошибок системы модерации пропишите команду /report. Также модераторы сами просматривают действия бота.
        В крайних случаях можете написать нам на почту operawifi.mini.net.win.2000@gmail.com или другим контактам связи по команде /contacts""",
        "shutdown_bot": "!ВНИМАНИЕ! Не запланированое техническое отключение автоматической системы модерации, отправка сообщений временно отключена!",
        "restore_communication": "✅ Работа автоматической системы модерации восстановлена, возможность отправки сообщений восстановлена. Просим прощения за технические не поладки.",
        "off_sending_error": "Не удалось отключить отправку сообщений в",
        "on_sending_error": "Не удалось включить отправку в",
        "send_notice_error": "Не удалось отправить уведомление в",
        "reputation_constants": "Константы репутаций",
        "points_to_mute": "Очков нарушений до мута",
        "violations_is_equal": "Нарушение равно",
        "points": "очков",
        "user_rep": "репутации от пользователей равно",
        "moder_rep": "репутации от модераторов равно",
        "report_error": "Ошибка записи обращения по /report",
        "need_a_number": "❌ введите число.",
        "all": "Всего",
        "added": "Добавлено",
        "rep_points": "очков репутации",
        "for_user": "пользователю",
        "removed": "Снято",
        "user": "Пользователь",
        "minutes": "минут",
        "muted": "замучен",
        "on2": "на",
        "mute_error": "Ошибка при муте пользователя",
        "unmuted": "размучен",
        "unmute_error": "Ошибка при размуте пользователя",
        "ban_error": "Ошибка при бане пользователя",
        "banned": "заблокирован",
        "unbanned": "разблокирован",
        "unbanned_error": "Ошибка разблокировки пользователя",
        "number_must_more_0": "❌ Число должно быть больше 0",
        "remove_error": "❌ Невозможно убрать",
        "violations": "нарушений",
        "the_user_has": "У пользователя",
        "only": "только",
        "was": "Было",
        "it_became": "Стало",
        "base_reloaded": "Базы данных перезагружены",
        "user_banned_for_base": "был заблокирован, так как находится в соответствующей базе",
        "update_error": "Ошибка обновления",
        "for": "для",
        "stop_signal_detected": ">>> Получен сигнал остановки (Ctrl + C)",
        "start_bot": ">>> Запуск бота...",
        "connect_timeout": ">>> Timeout соединения. Переподключение через 5 секунд...",
        "bot_off": ">>> Бот - выключен",
        "welcome_your_is_bot": "добро пожаловать! Подтвердите, что вы не бот.",
        "send_code": "Отправите код",
        "send_emoji": "Отправьте эмодзи",
        "send_result": "Введите результат примера",
        "welcome": "добро пожаловать в чат!",
        "was_kicked": "был исключен из чата (неправильный ответ на капчу).",
        "was_banned": "был забанен (множественные попытки обхода капчи).",
        "attempts": "попыток",
        "wrong_send": "Неправильно! Осталось",
        # captcha.py
        "enabling_applications_error": "Ошибка при включении заявок",
        "accepting_application_error": "Ошибка при принятии заявки от",
        "accepting_on": "завершен. Заявки отключены, все ожидающие приняты.",
        "timer_for_group": "Таймер для группы",
        "has_canceled": "был отменен.",
        "error_in": "Ошибка в",
        # create_backups.py
        "old_bakcup_delete": "Удалён старый бэкап",
        "create_backup": "Создан бэкап",
        "start_backup_create": "Стартовый бэкап создан",
        "create_backups_startef": "Система резервного копирования запущена, интервал",
        "seconds": "секунд",
        "unlock_all": "Разблокированы все",
        "users_on": "пользователей на",
        # data_base.py
        "load_replacements_error": "Ошибка загрузки замены символов",
        "data_save_in": "Данные сохранены в",
        "save_error": "Ошибка сохранения",
        "data_base_error": "Ошибка базы данных для пользователя",
        "in_command": "при команде",
        # jokes.py
        "audio_send": "Аудиофайл отправлен ответом на сообщение",
        "file_not_found": "Файл не найден",
        "media_send_error": "Ошибка при отправке медиа",
        "error": "Ошибка",
        "forwarded_from_cache": "Переслано из кеша",
        "forwarded_from_cache_error": "Ошибка при пересылке из кеша",
        "send_for_cache": "Отправлено и закешировано",
        "cache_media_all": "принудительное кеширование всех файлов",
        "cache_media": "кеширование только новых файлов",
        "starting": "Начинаю",
        "cache_clear": "Все старые ID сообщений удалены из кеша",
        "cache_clear_error": "Ошибка при очистке кеша",
        "dir_not_found": "Каталог не найден",
        "cache_media_error": "Ошибка при кешировании",
        "delete_old_cache_id": "Удален старый ID сообщения для",
        "delete_old_cache_id_error": "Ошибка при удалении старого ID",
        "cache_media_success": "✅ Кеширование завершено!\n📊 Статистика:",
        "cached": "✅ Закешировано",
        "file2": "файлов",
        "skipped": "➡️ Пропущено",
        "errors": "❌ Ошибок",
        "file_wit_errors": "⚠️ Файлы с ошибками",
        "and": "и ещё",
        "about_joining": "о вступлении",
        "new_user": "Новый пользователь",
        "joined_in": "вступил в чат в",
        "send_hello_error": "Ошибка при отправки приветствия",
        "delete_message_error": "Ошибка при удалении сообщения",
        # system_functions.py
        "user_not_found": "Не удалось найти пользователя",
        "add_violation_error": "Ошибка добавления нарушения для",
        "get_user_info_error": "Ошибка получения данных пользователя",
        "moderator": "💪 Модератор",
        "member": "🗣️ Участник",
        "status": "Статус",
        "is_banned": "⛔ ЗАБАНЕН",
        "to": "До",
        "no_mutes": "Нет активных мутов",
        "user_statistics": "📊 Статистика пользователя",
        "user_type": "✍️ Тип пользователя",
        "join_date": "📅 Дата вступления",
        "send_messages": "💬 Отправлено сообщений",
        "deleted_messages": "❌ Удалено сообщений",
        "edited_messages": "✏️ Отредактировано сообщений",
        "rep_from_users": "⭐ Репутация от пользователей",
        "rep_from_moderators": "🎩 Репутация от модераторов",
        "mutes": "🔇 Муты",
        "user_muted": "🔇 Пользователь замучен на",
        "this": "Это",
        "mute": "мут",
        "get_ip_error": "Ошибка получения IP для",
        # text_handler.py
        "from_the_user": "от пользователя",
        "message_delete_for_bot": "Сообщение было удалено автоматической системой модерации.",
        "spam_detect": "Обнаружен спам от пользователя",
        "save_delete_message_error": "Ошибка при сохранении удалённого сообщения пользователя",
    },
    # Английский Язык
    "en": {
        "help_text":  """General commands:
        /help - Show this help message
        /status - Bot status
        /data - User information

        Moderator commands:
        /rep @user [points] - Add reputation points to a user
        /minus_rep @user [points] - Deduct reputation points from a user
        /mute @user [minutes] - Mute a user
        /unmute @user - Unmute a user
        /ban @user - Ban a user
        /unban @user - Unban a user
        /clear @user [points] - Clear a user's violations
        /reload - Reload databases""",
        "bot_status": "📊 Bot status",
        "bot_active": "✅ Bot is active",
        "total_users": "👥 Total users",
        "debug_mode": "🛡️ Debug mode",
        "debug_mode_text": "🗒 Text debug mode",
        "debug_mode_jokes": "🤣 Joke debug mode",
        "loging": "📝 Logging",
        "on": "Enabled",
        "off": "Disabled",
        "bot_name": '"Chat Protection - NEO Organization" bot v',
        "about_bot_text": f"""
        Free bot moderator for chat protection distributed under AGPL license 
        Created by NEO Organization 
        Powered by Department K 
        Coded by AnonimNEO (Guthub or Codeberg) 

        Special thanks: 
        -Assistance in testing: 
        --Alexik 

        NEO Organization - Copyleft {copyleft_years}""", 
        "bot_rules": """It is prohibited in NEO Organization chats: 
        1) Policy discussion 
        2) Swear words, insults, threats, etc. 
        3) Spam, DDoS, phishing, scam, advertising, etc. 

        The administration (hereinafter referred to as moderators) of this group has the right to: 
        1) Edit the group rules, as well as the settings of the automatic moderation system (hereinafter referred to as the bot) at your discretion. (If there are changes, you will be notified in the group itself by a bot or moderation). 
        2) Correct the bot’s decisions, as well as muddy, ban, etc. at your discretion. 
        3) In the event of force majeure, all of the above rules and rights may not be observed by the moderators, and a “blackout” (temporary blocking) of the group is also possible to eliminate threats and restore the functionality of the bot and the group. 

        For not following the rules, you may ultimately be blocked from all NEO Organization groups, and also added to the corresponding public database of bots or inappropriate users. 

        In case of errors in the moderation system, enter the /report command. Moderators also review the bot’s actions themselves. 
        In extreme cases, you can write to us at operawifi.mini.net.win.2000@gmail.com or other communication contacts using the command /contacts""",
        "shutdown_bot": "! ATTENTION! Unplanned technical shutdown of the automatic moderation system, sending messages is temporarily disabled!", 
        "restore_communication": "✅ The automatic moderation system has been restored, the ability to send messages has been restored. We apologize for the technical problems.", 
        "off_sending_error": "Failed to disable sending messages to", 
        "on_sending_error": "Failed to enable sending to", 
        "send_notice_error": "Failed to send notification to", 
        "reputation_constants": "Reputation constants", 
        "points_to_mute": "Violation points to mute", 
        "violations_is_equal": "Violations equal", 
        "points": "points", 
        "user_rep": "reputation from users equals", 
        "moder_rep": "reputation from moderators is equal to", 
        "report_error": "Error recording request for /report",
        "need_a_number": "❌ Please enter a number.",
        "all": "Total",
        "added": "Added",
        "rep_points": "reputation points",
        "for_user": "to user",
        "removed": "Removed",
        "user": "User",
        "minutes": "minutes",
        "muted": "muted",
        "on2": "on",
        "mute_error": "Error muting user",
        "unmuted": "unmuted",
        "unmute_error": "Error unmuting user",
        "ban_error": "Error banning user",
        "banned": "banned",
        "unbanned": "unbanned",
        "unbanned_error": "Error unbanning user",
        "number_must_more_0": "❌ Number must be greater than 0",
        "remove_error": "❌ Unable to remove",
        "violations": "violations",
        "the_user_has": "The user has",
        "only": "only",
        "was": "Was",
        "it_became": "Became",
        "base_reloaded": "Databases reloaded",
        "user_banned_for_base": "was banned because they are in the corresponding database",
        "update_error": "Update error",
        "for": "for",
        "stop_signal_detected": ">>> Stop signal received (Ctrl + C)",
        "start_bot": ">>> Starting bot...",
        "connect_timeout": ">>> Connection timeout. Reconnecting in 5 seconds...",
        "bot_off": ">>> Bot is off",
        "welcome_your_is_bot": "Welcome! Please confirm you are not a bot.",
        "send_code": "Send the code",
        "send_emoji": "Send the emoji",
        "send_result": "Enter the result of the math problem",
        "welcome": "Welcome to the chat!",
        "was_kicked": "was kicked from the chat (incorrect CAPTCHA answer).",
        "was_banned": "was banned (multiple attempts to bypass the CAPTCHA).",
        "attempts": "attempts",
        "wrong_send": "Incorrect! Remaining attempts:",
        # captcha.py
        "enabling_applications_error": "Error enabling applications",
        "accepting_application_error": "Error accepting application from",
        "accepting_on": "completed. Applications disabled; all pending ones accepted.",
        "timer_for_group": "Timer for group",
        "has_canceled": "was cancelled.",
        "error_in": "Error in",
        # create_backups.py
        "old_bakcup_delete": "Old backup deleted",
        "create_backup": "Backup created",
        "start_backup_create": "Initial backup created",
        "create_backups_startef": "Backup system started, interval",
        "seconds": "seconds",
        "unlock_all": "All unblocked",
        "users_on": "users on",
        # jokes.py
        "audio_send": "Audio file sent as a reply to the message",
        "file_not_found": "File not found",
        "media_send_error": "Error sending media",
        "error": "Error",
        "forwarded_from_cache": "Forwarded from cache",
        "forwarded_from_cache_error": "Error forwarding from cache",
        "send_for_cache": "Sent and cached",
        "cache_media_all": "force caching all files",
        "cache_media": "caching only new files",
        "starting": "Starting",
        "cache_clear": "All old message IDs removed from cache",
        "cache_clear_error": "Error clearing cache",
        "dir_not_found": "Directory not found",
        "cache_media_error": "Caching error",
        "delete_old_cache_id": "Old message ID deleted for",
        "delete_old_cache_id_error": "Error deleting old ID",
        "cache_media_success": "✅ Caching complete!\n📊 Statistics:",
        "cached": "✅ Cached",
        "file2": "files",
        "skipped": "➡️ Skipped",
        "errors": "❌ Errors",
        "file_wit_errors": "⚠️ Files with errors",
        "and": "and",
        "about_joining": "about joining",
        "new_user": "New user",
        "joined_in": "joined the chat at",
        "send_hello_error": "Error sending greeting",
        "delete_message_error": "Error deleting message",
        # system_functions.py
        "user_not_found": "User not found",
        "add_violation_error": "Error adding violation for",
        "get_user_info_error": "Error retrieving user data",
        "moderator": "💪 Moderator",
        "member": "🗣️ Member",
        "status": "Status",
        "is_banned": "⛔ BANNED",
        "to": "Until",
        "no_mutes": "No active mutes",
        "user_statistics": "📊 User statistics",
        "user_type": "✍️ User type",
        "join_date": "📅 Join date",
        "send_messages": "💬 Messages sent",
        "deleted_messages": "❌ Messages deleted",
        "edited_messages": "✏️ Messages edited",
        "rep_from_users": "⭐ Reputation from users",
        "rep_from_moderators": "🎩 Reputation from moderators",
        "mutes": "🔇 Mutes",
        "user_muted": "🔇 User muted for",
        "this": "This",
        "mute": "mute",
        "get_ip_error": "Error retrieving IP for",
        # text_handler.py
        "from_the_user": "from user",
        "message_delete_for_bot": "The message was deleted by the automated moderation system.",
        "spam_detect": "Spam detected from user",
"save_delete_message_error": "Error saving the deleted user message",
    },
    # Украинский Язык
    "ua": {
        "help_text": """Загальні команди:
        /help - Показати цю довідку
        /status - Статус бота
        /data - Інформація про користувача

        Команди модератора:
        /rep @user [points] - Додати репутацію користувача
        /minus_rep @user [points] - Зменшити репутацію користувача
        /mute @user [minutes] - Заглушити користувача
        /unmute @user - Розмутити користувача
        /ban @user - Забанити користувача
        /unban @user - Розбанити користувача
        /clear @user [points] - Очистити порушення користувача
        /reload - Перезавантажити бази даних""",
        "bot_status": "📊 Статус бота",
        "bot_active": "✅ Бот активний",
        "total_users": "👥 Всього користувачів",
        "debug_mode": "🛡️ Режим налагодження",
        "debug_mode_text": "🗒 Режим налагодження для тексту",
        "debug_mode_jokes": "🤣 Режим налагодження для жартів",
        "loging": "📝 Логування",
        "on": "Увімкнено",
        "off": "Відключено",
        "bot_name": 'Бот "Захист чату - NEO Organization" v',
        "about_bot_text": f""" 
        Вільний бот модератор для захисту чату, що розповсюджується за ліцензією AGPL 
        Created by NEO Organization 
        Powered by Departament K 
        Coded by AnonimNEO (Guthub or Codeberg) 

        Особливі подяки: 
        -Допомога в тестуванні: 
        --Олексик 

        NEO Organization - Copyleft {copyleft_years}""", 
        "bot_rules": """У чатах NEO Organization забороняється: 
        1) Обговорення політики 
        2) Мати, образи, погрози тощо 
        3) Спам, DDoS, фішинг, скав, реклама тощо 

        Адміністрація (далі модератори) цієї групи мають право: 
        1) Редагувати правила групи, а також налаштування автоматичної системи модерації (далі бот) на власний розсуд. (При змінах ви будете сповіщені у самій групі ботом або модерацією). 
        2) Коригувати рішення бота, і навіть каламутити, банити тощо на власний розсуд. 
        3) У разі форс-мажорів усі вище перелічені правила та права можуть не дотримуватися модераторами, а також можливий "блекаут" (тимчасове блокування) групи для усунення загроз та відновлення працездатності бота та групи. 

        За не дотримання правил зрештою ви можете бути заблоковані у всіх групах NEO Organization, а також додані у відповідну громадську базу ботів або не адекватних користувачів. 

        У разі помилок системи модерації, пропишіть команду /report. Також модератори самі переглядають події робота. 
        У крайніх випадках можете написати нам на пошту operawifi.mini.net.win.2000@gmail.com або іншим контактам зв'язку за командою /contacts""",
        "shutdown_bot": "! УВАГА! Незаплановане технічне відключення системи автоматичної модерації, надсилання повідомлень тимчасово вимкнено!",
        "restore_communication": "✅ Автоматичну систему модерації відновлено, можливість надсилання повідомлень відновлено. Просимо вибачення за технічні проблеми.",
        "off_sending_error": "Не вдалося вимкнути надсилання повідомлень",
        "on_sending_error": "Не вдалося ввімкнути надсилання",
        "send_notice_error": "Не вдалося надіслати сповіщення",
        "reputation_constants": "Константи репутації",
        "points_to_mute": "Точки порушення для вимкнення",
        "violations_is_equal": "Порушення рівні",
        "points": "бали",
        "user_rep": "репутація користувачів дорівнює",
        "moder_rep": "репутація модераторів дорівнює",
        "report_error": "Помилка запису запиту для /report",
        "need_a_number": "❌ введіть число.",
        "all": "Усього",
        "added": "Додано",
        "rep_points": "окулярів репутації",
        "for_user": "користувачу",
        "removed": "Знято",
        "user": "Користувач",
        "minutes": "хвилин",
        "muted": "замучений",
        "on2": "на",
        "mute_error": "Помилка при каламуті користувача",
        "unmuted": "розмучений",
        "unmute_error": "Помилка при розмуті користувача",
        "ban_error": "Помилка при лазні користувача",
        "banned": "заблокований",
        "unbanned": "розблокований",
        "unbanned_error": "Помилка розблокування користувача",
        "number_must_more_0": "❌ Число має бути більше 0",
        "remove_error": "❌ Неможливо видалити",
        "violations": "порушень",
        "the_user_has": "У користувача",
        "only": "тільки",
        "was": "Було",
        "it_became": "Стало",
        "base_reloaded": "Бази даних перезавантажені",
        "user_banned_for_base": "було заблоковано, оскільки знаходиться у відповідній базі",
        "update_error": "Помилка оновлення",
        "for": "для",
        "stop_signal_detected": ">>> Отриманий сигнал зупинки (Ctrl + C)",
        "start_bot": ">>> Запуск бота...",
        "connect_timeout": ">>> Timeout з'єднання. Перепідключення через 5 секунд...",
        "bot_off": ">>> Бот - вимкнений",
        "welcome_your_is_bot": "ласкаво просимо! Підтвердіть, що ви не бот.",
        "send_code": "Надіслати код",
        "send_emoji": "Надправте емодзі",
        "send_result": "Введіть результат прикладу",
        "welcome": "ласкаво просимо в чат!",
        "was_kicked": "було виключено з чату (неправильна відповідь на капчу).",
        "was_banned": "був забанен (множинні спроби обходу капчі).",
        "attempts": "спроб",
        "wrong_send": "Неправильно! Залишилось",
        # captcha.py
        "enabling_applications_error": "Помилка при включенні заявок",
        "accepting_application_error": "Помилка при прийнятті заявки від",
        "accepting_on": "завершено. Заявки відключені, всі, хто очікує, прийнято.",
        "timer_for_group": "Таймер для групи",
        "has_canceled": "було скасовано.",
        "error_in": "Помилка в",
        # create_backups.py
        "old_bakcup_delete": "Видалено старий бекап",
        "create_backup": "Створено бекап",
        "start_backup_create": "Стартовий бекап створений",
        "create_backups_startef": "Система резервного копіювання запущена, інтервал",
        "seconds": "секунд",
        "unlock_all": "Розблоковані всі",
        "users_on": "користувачів на",
        # jokes.py
        "audio_send": "Аудіофайл надіслано відповіддю на повідомлення",
        "file_not_found": "Файл не знайдено",
        "media_send_error": "Помилка надсилання медіа",
        "error": "Помилка",
        "forwarded_from_cache": "Переслано з кеша",
        "forwarded_from_cache_error": "Помилка при пересиланні з кеша",
        "send_for_cache": "Відправлено та закешовано",
        "cache_media_all": "примусове кешування всіх файлів",
        "cache_media": "кешування тільки нових файлів",
        "starting": "Починаю",
        "cache_clear": "Всі старі ID повідомлення видалені з кеша",
        "cache_clear_error": "Помилка при очищенні кеша",
        "dir_not_found": "Каталог не знайдено",
        "cache_media_error": "Помилка при кешуванні",
        "delete_old_cache_id": "Видалено старий ID повідомлення для",
        "delete_old_cache_id_error": "Помилка при видаленні старого ID",
        "cache_media_success": "✅ Кешування завершено!\n📊 Статистика:",
        "cached": "✅ Закешовано",
        "file2": "файлів",
        "skipped": "➡️ Пропущено",
        "errors": "❌ Помилок",
        "file_wit_errors": "⚠️ Файли з помилками",
        "and": "і ще",
        "about_joining": "про вступ",
        "new_user": "Новий користувач",
        "joined_in": "вступив до чату",
        "send_hello_error": "Помилка при надсиланні привітання",
        "delete_message_error": "Помилка видалення повідомлення",
        # system_functions.py
        "user_not_found": "Не вдалося знайти користувача",
        "add_violation_error": "Помилка додавання порушення для",
        "get_user_info_error": "Помилка отримання даних користувача",
        "moderator": "💪 Модератор",
        "member": "🗣️ Учасник",
        "status": "Статус",
        "is_banned": "⛔ ЗАБАНЕН",
        "to": "До",
        "no_mutes": "Немає активних мутів",
        "user_statistics": "📊 Статистика користувача",
        "user_type": "✍️ Тип користувача",
        "join_date": "📅 Дата вступу",
        "send_messages": "💬 Надіслано повідомлення",
        "deleted_messages": "❌ Видалено повідомлень",
        "edited_messages": "✏️ Відредаговано повідомлень",
        "rep_from_users": "⭐ Репутація від користувачів",
        "rep_from_moderators": "🎩 Репутація від модераторів",
        "mutes": "🔇 Мути",
        "user_muted": "🔇 Користувач замучений на",
        "this": "Це",
        "mute": "мут",
        "get_ip_error": "Помилка отримання IP для",
        # text_handler.py
        "from_the_user": "від користувача",
        "message_delete_for_bot": "Повідомлення видалено автоматичною системою модерації.",
        "spam_detect": "Знайдено спам від користувача",
        "save_delete_message_error": "Помилка збереження видаленого повідомлення користувача",
    }
}



# Возвращаем нужный текст или сам ключ если нужного текста нет в текущем языке
def l(key, language=CURRENT_LOCALIZATION):
    """Функция для получения текста из локализации
    key - имя ключа текста/реплики/диалога
    language - Язык на котором вернуть текст
    return - функция возвращает текст из локализации, если такого ключа в указанной локализации нет то будет возвращён сам ключ"""
    return localizations.get(language, {}).get(key) or key
