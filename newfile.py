import telebot

TOKEN = "8518877609:AAHpRa32gH8UY9o3uN7K1PQP8epq2MKtKd4"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot is live on Render 🚀")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, message.text)

print("Bot running...")
bot.polling()