import telebot
import random

    
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("")
    
@bot.message_handler(commands=['Start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome! Here you can do funny things. type '/Help' for the list of commands")
        
@bot.message_handler(commands=['Help'])
def send_help(message):
    bot.reply_to(message, """Here are the commands:
                /Start: the introduction to the bot
                /Help: list of the commands
                /Poll: Asks you a question
                /Meme: Sends a random meme
                /Coin: Flips a coin""")
    
@bot.message_handler(commands=["Poll"])
def create_poll(message):
    bot.send_message(message.chat.id, "English Article Test")
    answer_options = ["a", "an", "the", "-"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="We are going to '' park.",
        options=answer_options,
        type="quiz",
        correct_option_id=2,
        is_anonymous=False,
    )


@bot.poll_answer_handler()
def handle_poll(poll):
    # This handler can be used to log User answers and to send next poll
    pass

import os

@bot.message_handler(commands=['Meme'])
def send_meme(message):
    image = random.choice( os.listdir("Memes"))
    with open(f'Memes/{image}', 'rb') as f:
        bot.send_photo(message.chat.id, f)
        
@bot.message_handler(commands=['Coin'])
def coinflip(message):
    coinstates = ["Heads!", "Tails!"]
    coin = random.choice(coinstates)
    bot.reply_to(message, "You got: " + coin)

bot.polling()
