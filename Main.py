
import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is not set")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "سلام! به دستیار بورس من خوش آمدی. ربات آماده دریافت درخواست است."
    )

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "درخواست شما دریافت شد.")

bot.infinity_polling()
