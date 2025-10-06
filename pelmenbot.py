import telebot
import random
import time
from telebot import types

BOT_TOKEN = "8253168564:AAEpunqjV2-kwVPtRKnncfiyqvxpSVrcq6c"
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не указан!")

bot = telebot.TeleBot(BOT_TOKEN)

# Хранилище данных для фарма пельменей
user_data = {}

class UserFarm:
    def __init__(self, user_id):
        self.user_id = user_id
        self.pelmeni = 0
        self.last_farm_time = 0
        self.total_earned = 0

# Основные команды
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    help_text = """
🥟 Привет! Я ПельменьБот! 🥟

📜 Список команд:
/pelmenka - Угадаю сколько пельменей у тебя в холодильнике
/farm - Нафармить пельменей (раз в час)
/my_balance - Проверить свой баланс пельменей
/help - Помощь по боту
"""
    bot.reply_to(message, help_text)

# Команда угадывания пельменей
@bot.message_handler(commands=['pelmenka'])
def send_pelmen_count(message):
    user = message.from_user
    mention = f"@{user.username}" if user.username else user.first_name
    
    MESSAGES = [
        f"Мне шепчет холодильник: их 0! Ведь ты, {mention}, их уже съел.",
        "Ого! Их 78743757345735793479085793000000000000000 квадраллионов! Можно я их все съем??",
        "Я не нашел ответа, ведь бумажку, где написано количество пельменей, ты украл еще в прошлом веке.",
        f"Я чувствую энергию твоих пельменей, {mention}... Значит, их уже нет — они давно превратились в какашки.",
        "Я устал думать...",
        f"{mention}, звоню в ФБР... Они говорят, что у тебя 475735778965754789678578 пельменей!",
        f"{mention}, твоих пельменей нету!",
        "Вижу в ауре морозильника: 566 пельменей.",
        "Секретный источник сообщил: 702 пельменей!",
        "Секретный источник сообщил: 42 пельменя.",
        "Холодные духи шепнули: у тебя 4444444444444444444444 пельменей!",
        "Твои пельмени сказали тебе привет!",
        "Я не хочу говорить, где твои пельмени...",
        "У тебя было 50 пельменей, но, к сожалению, я их съел.",
        "Я уверен на 1000 процентов, что у тебя в морозилке 95 пельменей!",
        "У тебя 99 чебурек пельменей."
    ]  
    
    random_message = random.choice(MESSAGES)
    bot.reply_to(message, random_message)
    
    # 30% шанс показать информацию об авторе
    if random.random() < 0.3:
        bot.send_message(message.chat.id, "Бот сделан: @maxplay_14", disable_notification=True)

# Система фарма пельменей
@bot.message_handler(commands=['farm'])
def farm_pelmeni(message):
    user_id = message.from_user.id
    
    if user_id not in user_data:
        user_data[user_id] = UserFarm(user_id)
    
    user = user_data[user_id]
    current_time = time.time()
    
    if current_time - user.last_farm_time < 3600:
        wait_time = 3600 - (current_time - user.last_farm_time)
        bot.reply_to(message, f"⏳ Ты уже фармил пельмени! Возвращайся через {int(wait_time/60)} минут.")
        return
    
    pelmeni_earned = random.randint(5,800)
    user.pelmeni += pelmeni_earned
    user.total_earned += pelmeni_earned
    user.last_farm_time = current_time
    
    bot.reply_to(message, f"🥟 Ты нафармил {pelmeni_earned} пельменей! Возвращайся через час за новой порцией.")

@bot.message_handler(commands=['my_balance'])
def show_balance(message):
    user_id = message.from_user.id
    
    if user_id not in user_data:
        user_data[user_id] = UserFarm(user_id)
    
    user = user_data[user_id]
    current_time = time.time()
    time_left = 3600 - (current_time - user.last_farm_time) if current_time - user.last_farm_time < 3600 else 0
    
    if time_left > 0:
        time_msg = f"\n⏳ До следующего фарма: {int(time_left/60)} минут"
    else:
        time_msg = "\n🟢 Можно фармить пельмени снова! /farm"
    
    bot.reply_to(message, f"💰 Твой баланс:\n🥟 Пельменей: {user.pelmeni}\n💵 Всего заработано: {user.total_earned}{time_msg}")

if __name__ == "__main__":
    print("Бот запущен!")
    bot.infinity_polling()