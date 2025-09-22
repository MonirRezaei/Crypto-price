
import telebot
import requests

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
TOKEN = "8187999483:AAGnbJkN2uS7vsb2c8eeGDvi2BdWdi9vLOo"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def show_price(message):
    symbol = (message.text)
    response = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={symbol}&vs_currencies=usd")
    print(response)
    data =response.json()
    print(data)
    if response.status_code == 400:
    	bot.reply_to(message, "Your symbol is not valid")
    # if response.status_code  == 200:
        # price = data[f"{symbol}]["usd"]
        # bot.reply_to(message, price)
        # print(price)

    try:
        price = data[symbol]["usd"]
        bot.reply_to(message, f"💲 قیمت {symbol}: {price} USD")
    except KeyError:
        bot.reply_to(message, "⛔️ نماد ارز معتبر نیست یا اطلاعاتی پیدا نشد")

bot.infinity_polling()