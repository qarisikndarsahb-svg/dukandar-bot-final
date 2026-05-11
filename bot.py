import telebot
import os

BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

# /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, """Assalam o Alaikum Haji Sahab! 🕌
    
Main Bismillah General Store ka bot hun.
    
Ye cheezein available hain:
1. Surf - 200 Rs
2. Soap - 100 Rs  
3. Biscuit - 50 Rs
4. Cold Drink - 120 Rs

Order karne ke liye item ka naam likhen.
Shukriya!""")

# Har message ka jawab
@bot.message_handler(func=lambda message: True)
def order_handler(message):
    item = message.text.lower()
    
    if 'surf' in item:
        bot.reply_to(message, "Surf ka order note kar liya. 200 Rs bante hain. Cash on delivery ✅")
    elif 'soap' in item:
        bot.reply_to(message, "Soap ka order note kar liya. 100 Rs bante hain. Cash on delivery ✅")
    elif 'biscuit' in item:
        bot.reply_to(message, "Biscuit ka order note kar liya. 50 Rs bante hain. Cash on delivery ✅")
    elif 'drink' in item or 'cold' in item:
        bot.reply_to(message, "Cold Drink ka order note kar liya. 120 Rs bante hain. Cash on delivery ✅")
    else:
        bot.reply_to(message, "Haji sahab ye item nahi hai. Surf, Soap, Biscuit, Cold Drink mein se choose karein.")

print("Bot start ho gaya...")
bot.infinity_polling()
