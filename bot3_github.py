import telebot
from datetime import datetime

TOKEN = '8321249180:AAHl5caY1YnwLh_4UhBZYbIcX0X-CHkFVOU'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, '✅ Bot 3 LIVE! Commands: /start /help /echo /time')

@bot.message_handler(commands=['help'])
def help_cmd(m):
    bot.reply_to(m, 'Commands:\n/start - Start bot\n/echo your text - Repeat text\n/time - Show server time')

@bot.message_handler(commands=['echo'])
def echo(m):
    text = m.text.replace('/echo ', '', 1)
    bot.reply_to(m, f'You said: {text}')

@bot.message_handler(commands=['time'])
def time_cmd(m):
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    bot.reply_to(m, f'Abuja time: {now}')

print('Bot 3 started with new token...')
bot.polling(none_stop=True, timeout=60)
