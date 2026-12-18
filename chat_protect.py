# Данное Свободное Программное Обеспечение распространяется по лицензии AGPL-3.0-only или AGPL-3.0-or-later
# Вы имеете право копировать, изменять, распространять, взимать плату за физический акт передачи копии, и вы можете по своему усмотрению предлагать гарантийную защиту в обмен на плату
# ДЛЯ ИСПОЛЬЗОВАНИЯ ДАННОГО СВОБОДНОГО ПРОГРАММНОГО ОБЕСПЕЧЕНИЯ, ВАМ НЕ ТРЕБУЕТСЯ ПРИНЯТИЕ ЛИЦЕНЗИИ GNU AGPL v3.0 или более поздней версии
# В СЛУЧАЕ РАСПРОСТРАНЕНИЯ ОРИГИНАЛЬНОЙ ПРОГРАММЫ И/ИЛИ МОДЕРНИЗИРОВАННОЙ ВЕРСИИ И/ИЛИ ИСПОЛЬЗОВАНИЕ ИСХОДНИКОВ В СВОЕЙ ПРОГРАММЕ, ВЫ ОБЯЗАНЫ ЗАДОКУМЕНТИРОВАТЬ ВСЕ ИЗМЕНЕНИЯ В КОДЕ И ПРЕДОСТАВИТЬ ПОЛЬЗОВАТЕЛЯМ ВОЗМОЖНОСТЬ ПОЛУЧИТЬ ИСХОДНИКИ ВАШЕЙ КОПИИ ПРОГРАММЫ, А ТАКЖЕ УКАЗАТЬ АВТОРСТВО ДАННОГО ПРОГРАММНОГО ОБЕСПЕЧЕНИЯ
# ПРИ РАСПРОСТРАНЕНИИ ПРОГРАММЫ И/ИЛИ ПРЕДОСТАВЛЕНИИ ДОСТУПА К НЕЙ ЧЕРЕЗ СЕТЕВОЙ ИНТЕРФЕЙС, ВЫ ОБЯЗАНЫ ПРЕДОСТАВИТЬ ВСЕ ТЕ ЖЕ ПРАВА ПОЛЬЗОВАТЕЛЮ ЧТО И МЫ ВАМ, А ТАКЖЕ ЛИЦЕНЗИЮ AGPL v3 И ДОСТУП К ИСХОДНОМУ КОДУ
# Прочитать полную версию лицензии вы можете по ссылке Фонда Свободного Программного Обеспечения - https://www.gnu.org/licenses/agpl-3.0.html
# Или в файле COPYING.txt в репозитории или архиве
# Copyleft 🄯 NEO Organization, Departament K 2026
# Coded by AnonimNEO (GitHub)

# Логирование
from loguru import logger
# API Telegram
from telebot.async_telebot import AsyncTeleBot
from telebot.types import ChatPermissions
from telebot import apihelper
from telebot import types
# Работа с базой данных
from datetime import datetime, timedelta
import requests
import sqlite3
import os
# Переподключения
import signal
# Асинхронность
import asyncio

# База данных
from data_base import init_database, load_list_from_file, load_replacements, ban_user, unban_user, add_reputation, subtract_reputation, data_operation
# Система бэкапов
from create_backups import schedule_backups
# Импорт основной конфигурации
from config import TOKEN, LOGGING, DEBUG_MODE, LOG_DIR, USE_PROXY, PROXY_URL, UNBAN_OWNER, ADMIN_ID, ENABLE_CHECK_IP, \
    VIOLATIONS_FOR_CHANGE_MODIFICATOR, DEBUG_CHECK_TEXT, DEBUG_JOKES, BOT_ID, REPORT_DIR, CAPTCHA_ATTEMPTS, ENABLE_CAPTCHA, \
    ENABLE_LIMITATION_LOGIN_IN_MINUTE, MAX_NEW_USERS_IN_MINUTE, MINUTE_TO_UNLOCK_GROUP, EXCEPTIONS_FILE, CHATS_FILE, OFF_FILE
# Импорт данных о базе данных
from config import DATABASE_FILE, BAD_WORDS_FILE, REPLACEMENTS_FILE, MODERATORS_FILE, ENABLE_JOKES, MEDIA_DIR
# Импорт данных для /reputation_constants
from config import MAX_VIOLATIONS, VIOLATION_POINTS_MULTIPLIER, REP_USER_DIVISOR, REP_MODERATOR_DIVISOR
# Импорт капчи
from captcha import get_random_captcha, user_captcha_attempts, check_captcha_answer, enable_join_requests_temporarily
# Импорт стандартных функций
from system_functions import is_moderator, get_user_data, extract_target_user_id, data, is_user_or_ip_banned, get_ip_address, \
    add_mute, get_user_name, add_new_user, get_active_new_users
# Импорт шуток
from jokes import send_audio_reply, cache_media, new_member, get_media_file_path
# Импорт обработки текста
from text_handler import messages_handler
# Локализация
from languages import l

chat_protect_version = "1.8.2 Alpha"

# Глобальный флаг для остановки бота
stop_event = asyncio.Event()
should_stop = False
user_violations = {}
KNOWN_CHATS = load_list_from_file(CHATS_FILE, 1)

# Логирование
if LOGGING:
    os.makedirs(LOG_DIR, exist_ok=True)
    logger.add(f"{LOG_DIR}/{datetime.now().strftime("%d-%m-%Y")}.txt", rotation="00:00")

# Инициализируем SQLite базу
init_database()

if USE_PROXY:
    apihelper.proxy = {
        "https": PROXY_URL,
        "http": PROXY_URL
    }
    bot = AsyncTeleBot(TOKEN)
else:
    bot = AsyncTeleBot(TOKEN)

@bot.message_handler(commands=["help"])
async def handle_help(message):
    if message.chat.type == "private":
        return
    await bot.reply_to(message, l("help_text"))



@bot.message_handler(commands=["status"])
async def handle_status(message):
    if message.chat.type == "private" :
        return

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    conn.close()

    if await is_moderator(bot, message.from_user.id):
        status_text = \
f"""{l("bot_status")}:
{l("bot_active")}
{l("total_users")}: {user_count}
{l("debug_mode")}: {l("on") if DEBUG_MODE else l("off")}
{l("debug_mode_text")}: {l("on") if DEBUG_CHECK_TEXT else l("off")}
{l("debug_mode_jokes")}: {l("on") if DEBUG_JOKES else l("off")}
{l("loging")}: {l("on") if LOGGING else l("off")}"""
    else:
        status_text = f'{l("bot_status")}:\n{l("bot_active")}'
    await bot.reply_to(message, status_text)



@bot.message_handler(commands=["about"])
async def handle_status(message):
    if message.chat.type == "private":
        return
    await bot.reply_to(message, f'{l("bot_name")}{chat_protect_version}\n{l("about_bot_text")}')



@bot.message_handler(commands=["rules"])
async def handle_status(message):
    if message.chat.type == "private":
        return
    await bot.reply_to(message, l("bot_rules"))



@bot.message_handler(commands=["reputation_constants"])
async def handle_status(message):
    if message.chat.type == "private":
        return
    await bot.reply_to(message, f"""{l("reputation_constants")}
{l("points_to_mute")}: {MAX_VIOLATIONS}
1 {l("violations_is_equal")} {VIOLATION_POINTS_MULTIPLIER} {l("points")}
{REP_USER_DIVISOR} {l("points")} {l("user_rep")} -1 {l("violations")}
{REP_MODERATOR_DIVISOR} {l("points")} {l("moder_rep")} -1 {l("violations")}""")



@bot.message_handler(commands=["report"])
async def handle_status(message):
    if message.chat.type == "private":
        return

    try:
        user_id = message.from_user.id
        # Извлекаем текст после команды /report
        text_after_command = message.text.split(maxsplit=1)
        report_text = text_after_command[1] if len(text_after_command) > 1 else ""

        os.makedirs(REPORT_DIR, exist_ok=True)
        # Записываем в файл
        with open(f"{REPORT_DIR}{user_id}_{datetime.now().strftime("%d, %m, %Y_%H-%M-%S")}.txt", "w") as f:
            f.write(report_text)

        await bot.reply_to(message, "Ваше обращение успешно зарегистрировано")

    except:
        logger.exception(l("report_error"))
        await bot.reply_to(message, l("report_error"))



@bot.message_handler(commands=["data"])
async def handle_data(message):
    if message.chat.type == "private":
        return
    await data(bot, message)



@bot.message_handler(commands=["rep"])
async def handle_rep(message):
    if message.chat.type == "private":
        return

    is_moder = await is_moderator(bot, message.from_user.id)

    target_user_id, points = await extract_target_user_id(bot, message, False)
    user_name = await get_user_name(bot, target_user_id)

    if target_user_id is None:
        return
    if not is_moder and points > 1:
        points = 1
    if points is None:
        points = 1

    add_reputation(target_user_id, points, is_moder)

    user_data = get_user_data(target_user_id)
    logger.success(f'{l("added")} {points} {l("rep_points")} {l("for_user")} {user_name} ({target_user_id}). {l("all")}: {user_data["reputation"]["moderator"]}')
    await bot.reply_to(message,f'{l("added")} {points} {l("rep_points")} {l("for_user")} {user_name} ({target_user_id}). {l("all")}: {user_data["reputation"]["moderator"]}')
    if ENABLE_JOKES:
        if target_user_id == BOT_ID:
            await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/rep_bot/"))



@bot.message_handler(commands=["minus_rep"])
async def handle_minus_rep(message):
    if message.chat.type == "private":
        return

    is_moder = await is_moderator(bot, message.from_user.id)

    target_user_id, points = await extract_target_user_id(bot, message, False)
    user_name = await get_user_name(bot, target_user_id)

    if target_user_id is None:
        return
    if not is_moder and points > 1:
        points = 1
    if points is None:
        points = 1

    subtract_reputation(target_user_id, points, is_moder)

    user_data = get_user_data(target_user_id)
    logger.success(f'{l("removed")} {points} {l("rep_points")} {l("for_user")} {target_user_id}. {l("all")}: {user_data["reputation"]["moderator"]}')
    await bot.reply_to(message, f'✅ {l("removed")} {points} {l("rep_points")} {l("for_user")} {user_name} ({target_user_id}). {l("all")}: {user_data["reputation"]["moderator"]}')



@bot.message_handler(commands=["mute"])
async def handle_mute(message):
    if message.chat.type == "private":
        return
    if await is_moderator(bot, message.from_user.id, True):
        return

    target_user_id, points = await extract_target_user_id(bot, message, False)
    user_name = await get_user_name(bot, target_user_id)

    if target_user_id is None:
        return
    if points is None:
        points = 5

    mute_until = datetime.now() + timedelta(minutes=points)

    # Записываем мут в БД
    add_mute(target_user_id, mute_until)

    try:
        await bot.restrict_chat_member(
            chat_id=message.chat.id,
            user_id=target_user_id,
            permissions=types.ChatPermissions(can_send_messages=False),
            until_date=int(mute_until.timestamp())
        )
        logger.success(f'{l("user")} {target_user_id} {l("muted")} {l("on2")} {points} {l("minutes")}')
        await bot.reply_to(message, f'✅ {l("user")} {user_name} ({target_user_id}) {l("muted")} {l("on2")} {points} {l("minutes")}.')
        if ENABLE_JOKES:
            await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/mute/"))
    except:
        logger.exception(f"{l("mute_error")} {target_user_id}")
        await bot.reply_to(message, f"❌ {l("mute_error")} {user_name} ({target_user_id}).")



@bot.message_handler(commands=["unmute"])
async def handle_unmute(message):
    if message.chat.type == "private":
        return
    if await is_moderator(bot, message.from_user.id, True):
        return

    target_user_id, points = await extract_target_user_id(bot, message, False)
    user_name = await get_user_name(bot, target_user_id)

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM mutations WHERE user_id = ?", (target_user_id,))

    conn.commit()
    conn.close()

    try:
        await bot.restrict_chat_member(
            chat_id=message.chat.id,
            user_id=target_user_id,
            permissions=types.ChatPermissions(can_send_messages=True)
        )
        logger.success(f"{l("user")} {target_user_id} {l("unmuted")}")
        await bot.reply_to(message, f"✅ {l("user")} {user_name} ({target_user_id}) {l("unmuted")}.")
        if ENABLE_JOKES:
            await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/unban-unmute/"))
    except:
        logger.exception(f"{l("unmute_error")} {target_user_id}")
        await bot.reply_to(message, f"❌ {l("unmute_error")} {user_name} ({target_user_id}).")



@bot.message_handler(commands=["ban"])
async def handle_ban(message):
    if message.chat.type == "private":
        return
    if await is_moderator(bot, message.from_user.id, True):
        return
    target_user_id, points = await extract_target_user_id(bot, message, False)

    try:
        if ENABLE_CHECK_IP:
            ip = await get_ip_address(target_user_id)
        else:
            ip = target_user_id
        success = ban_user(target_user_id, ip)
        await bot.kick_chat_member(message.chat.id, target_user_id)
    except:
        success = False
        logger.exception(f"{l("ban_error")} {target_user_id}")

    user_name = await get_user_name(bot, target_user_id)
    if success:
        await bot.reply_to(message, f"{l("user")} {user_name} ({target_user_id}) {l("banned")}.")
    else:
        await bot.reply_to(message, f"{l("ban_error")} {user_name} ({target_user_id}).")
    if ENABLE_JOKES:
        await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/ban/"))



@bot.message_handler(commands=["unban"])
async def handle_unban(message):
    if message.chat.type == "private":
        return
    if await is_moderator(bot, message.from_user.id, True):
        return

    target_user_id, points = await extract_target_user_id(bot, message, False)

    user_name = await get_user_name(bot, target_user_id)
    success = unban_user(target_user_id)
    if success:
        await bot.reply_to(message, f"{l("user")} {user_name} ({target_user_id}) {l("unbanned")}.")
    else:
        await bot.reply_to(message, f"{l("unbanned_error")} {user_name} ({target_user_id}).")
    if ENABLE_JOKES:
        await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/unban-unmute/"))



@bot.message_handler(commands=["clear"])
async def handle_clear(message):
    if message.chat.type == "private":
        return
    if await is_moderator(bot, message.from_user.id, True):
        return

    target_user_id, points = await extract_target_user_id(bot, message, False)
    user_name = await get_user_name(bot, target_user_id)

    user_data = get_user_data(target_user_id)
    current_violations = user_data["violations"]

    if points is None:
        points = 1

    if points > current_violations:
        await bot.reply_to(
            message,
            f'{l("remove_error")} {points} {l("violations")}. '
            f'{l("the_user_has")} {l("only")} {current_violations} {l("violations")}.'
        )
        return

    new_violations = current_violations - points
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET violations = ? WHERE user_id = ?", (new_violations, target_user_id))
    conn.commit()
    conn.close()

    await bot.reply_to(message,
        f'✅ {l("the_user_has")} {user_name} {l("removed")} {points} {l("violations")}.\n'
        f'{l("was")}: {current_violations} → {l("it_became")}: {new_violations}')
    if ENABLE_JOKES:
        await send_audio_reply(bot, message, get_media_file_path(rf"{MEDIA_DIR}/unban-unmute/"))



@bot.message_handler(commands=["reload"])
async def handle_reload(message):
    if message.chat.type == "private" :
        return
    if await is_moderator(bot, message.from_user.id, True):
        return

    global BAD_WORDS, EXCEPTION_WORDS, REPLACEMENTS, MODERATORS_IDS

    BAD_WORDS = load_list_from_file(BAD_WORDS_FILE)
    EXCEPTION_WORDS = load_list_from_file(EXCEPTIONS_FILE)
    REPLACEMENTS = load_replacements(REPLACEMENTS_FILE)
    MODERATORS_IDS = load_list_from_file(MODERATORS_FILE)

    logger.success(l("base_reloaded"))
    await bot.reply_to(message, f'✅ {l("base_reloaded")}.')



@bot.message_handler(commands=["cache_media"])
async def handle_cache_media(message):
    if message.chat.type == "private" :
        return
    if await is_moderator(bot, message.from_user.id):
        await cache_media(bot, message)



@bot.message_handler(content_types=["new_chat_members"])
async def handle_new_member(message):
    """Обработчик новых членов чата"""
    user_id = message.from_user.id
    user_name = await get_user_name(bot, user_id)

    # Проверка бана
    if ENABLE_CHECK_IP:
        ip = await get_ip_address(user_id)
        target_ban_status = is_user_or_ip_banned(user_id, ip)
    else:
        target_ban_status = is_user_or_ip_banned(user_id)

    if target_ban_status:
        ban_user(user_id, await get_ip_address(user_id) if ENABLE_CHECK_IP else None)
        await bot.kick_chat_member(message.chat.id, user_id)
        await bot.send_message(
            message.chat.id,
            f'{l("user")} {user_name} ({user_id}) {l("user_banned_for_base")}.'
        )
        return

    if ENABLE_CAPTCHA:
        # Инициализируем попытку капчи
        captcha = await get_random_captcha()
        user_captcha_attempts[user_id] = {
            "attempt": 0,
            "type": captcha["type"],
            "data": captcha,
            "chat_id": message.chat.id
        }

        # Отправляем капчу
        await bot.send_message(
            message.chat.id,
            f'{user_name}, {l("welcome_your_is_bot")}\n\n{captcha["message"]}',
            reply_to_message_id=message.message_id
        )

    if ENABLE_LIMITATION_LOGIN_IN_MINUTE:
        add_new_user(user_id)
        if len(get_active_new_users()) > MAX_NEW_USERS_IN_MINUTE:
            await enable_join_requests_temporarily(bot, message.chat.id, MINUTE_TO_UNLOCK_GROUP)

    if ENABLE_JOKES:
        await new_member(bot, message)



@bot.message_handler(func=lambda msg: msg.from_user.id in user_captcha_attempts)
async def handle_captcha_answer(message):
    """Обработчик ответов на капчу"""
    user_id = message.from_user.id

    if user_id not in user_captcha_attempts:
        return

    attempt_data = user_captcha_attempts[user_id]
    chat_id = attempt_data["chat_id"]
    user_name = await get_user_name(bot, user_id)

    text = message.text

    if text is None:
        # (стикер, фото, голосовое и т.д) - считаем неудачной попыткой
        attempt_data["attempt"] += 1
        passed = False
        should_remove = attempt_data["attempt"] >= CAPTCHA_ATTEMPTS
        await bot.send_message(chat_id,
            f'❌ ({user_id}) {l("wrong_send")} {remaining} {l("attempts")}.')
    else:
        passed, should_remove = await check_captcha_answer(user_id, text)
        await bot.send_message(chat_id,
            f'❌ ({user_id}) {l("wrong_send")} {remaining} {l("attempts")}.')

    if passed:
        await bot.send_message(chat_id, f'{user_name}, {l("welcome")}')
        del user_captcha_attempts[user_id]
        return

    try:
        await bot.delete_message(chat_id, message.message_id)
    except:
        logger.exception(f'{l("delete_message_error")} {message.message_id} ({user_id})')

    if should_remove:
        count = user_violations.get(user_id, 0) + 1
        user_violations[user_id] = count

        if count < 3:
            await bot.kick_chat_member(chat_id, user_id)
            await bot.send_message(chat_id, f'❌ {user_name} {l("was_kicked")}')
        else:
            ip = await get_ip_address(user_id) if ENABLE_CHECK_IP else None
            ban_user(user_id, ip)
            await bot.kick_chat_member(chat_id, user_id)
            await bot.send_message(chat_id, f'🚫 {user_name} {l("was_banned")}')
            del user_violations[user_id]

        del user_captcha_attempts[user_id]

    else:
        # Осталось ещё попытки
        remaining = CAPTCHA_ATTEMPTS - attempt_data["attempt"]
        await bot.send_message(chat_id,
            f'❌ {l("wrong_send")} {remaining} {l("attempts")}.')



@bot.message_handler(func=lambda m: True)
async def handle_message(message):
    if message.chat.type == "private" :
        return
    await messages_handler(bot, message)



@bot.edited_message_handler()
async def handle_edited_message(message):
    if message.chat.type == "private" :
        return

    user_id = message.from_user.id

    if ENABLE_CHECK_IP:
        ip = await get_ip_address(user_id)
        is_banned = is_user_or_ip_banned(user_id, ip)
    else:
        is_banned = is_user_or_ip_banned(user_id)

    if is_banned:
        try:
            await bot.delete_message(chat_id=message.chat.id, message_id=message.message_id)
        except:
            pass
        return

    # Увеличиваем счётчик отредактированных сообщений
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET edited_message_count = edited_message_count + 1 WHERE user_id = ?",
            (user_id,)
        )
        conn.commit()
        conn.close()
    except:
        logger.exception(f'{l("update_error")} edited_message_count {l("for")} {user_id}')

    await messages_handler(bot, message, VIOLATIONS_FOR_CHANGE_MODIFICATOR)



async def send_notice(chat_id, text):
    try:
        await bot.send_message(chat_id, text)
    except Exception as e:
        if "TOPIC_CLOSED" not in str(e):
            raise
        await bot.reopen_general_forum_topic(chat_id)
        try:
            await bot.send_message(chat_id, text)
        finally:
            await bot.close_general_forum_topic(chat_id)



async def shutdown_bot():
    os.makedirs("data", exist_ok=True)
    with open(OFF_FILE, "w") as f:
        f.write("yes")
    for chat_id in KNOWN_CHATS:
        try:
            await send_notice(chat_id, l("shutdown_bot"))
            await bot.set_chat_permissions(chat_id, ChatPermissions(can_send_messages=False))
        except:
            logger.exception(f'{l("off_sending_error")} {chat_id}')
        for mod_id in load_list_from_file(MODERATORS_FILE):
            try:
                await bot.restrict_chat_member(chat_id, int(mod_id), can_send_messages=True)
            except:
                pass # модератор, администратор группы или бот не имеет прав



async def restore_sending():
    if not os.path.exists(OFF_FILE):
        return
    with open(OFF_FILE) as f:
        if f.read().strip() != "yes":
            return
    for chat_id in KNOWN_CHATS:
        try:
            await bot.set_chat_permissions(chat_id, ChatPermissions(can_send_messages=True))
        except Exception as e:
            logger.error(f'{l("on_sending_error")} {chat_id}')
            continue
        try:
            await send_notice(chat_id, l("restore_communication"))
        except Exception as e:
            logger.error(f'{l("send_notice_error")} {chat_id}')
    with open(OFF_FILE, "w") as f:
        f.write("no")



def signal_handler(signum, frame):
    global should_stop
    logger.info(l("stop_signal_detected"))
    should_stop = True
    bot.stop_polling()



async def chat_protect_bot():
    """Запускаем бота модератора"""
    global should_stop

    loop = asyncio.get_running_loop()
    polling_task = None

    def on_sigint():
        global should_stop
        logger.info(l("stop_signal_detected"))
        should_stop = True
        if polling_task:
            polling_task.cancel()

    loop.add_signal_handler(signal.SIGINT, on_sigint)

    while not should_stop:
        try:
            logger.info(l("start_bot"))
            polling_task = asyncio.create_task(bot.infinity_polling(timeout=10,
                allowed_updates=["message", "edited_message", "callback_query"]))
            await polling_task
        except asyncio.CancelledError:
            break
        except Exception as e:
            if should_stop:
                break
            if isinstance(e, requests.exceptions.ConnectionError):
                if DEBUG_MODE:
                    logger.debug(l("connect_timeout"))
                await asyncio.sleep(5)
            elif isinstance(e, requests.exceptions.Timeout):
                if DEBUG_MODE:
                    logger.debug(l("connect_timeout"))
                await asyncio.sleep(5)
            else:
                if DEBUG_MODE:
                    logger.exception(l("connect_timeout"))
                await asyncio.sleep(5)

    await shutdown_bot()
    logger.info(l("bot_off"))



async def start_chat_protect_bot():
    """Главная функция для запуска:
     1) Резервного копирования БД
     2) Разблокировка Главного Админа (если UNBAN_OWNER=True)
     3) Запуск бота"""
    schedule_backups()

    if UNBAN_OWNER:
        from data_base import unban_user
        result = unban_user(user_id=ADMIN_ID)
        logger.info(result)

    await restore_sending()
    await chat_protect_bot()
    await bot.close_session()



if __name__ == "__main__":
    asyncio.run(start_chat_protect_bot())