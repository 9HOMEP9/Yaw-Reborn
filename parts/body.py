from parts.act import *
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from time import sleep

def body_bot(bot, my_id):
    def keyboard():
        markup = ReplyKeyboardMarkup(resize_keyboard = True)
        trnoff = KeyboardButton('Выключить ПК')
        rebt = KeyboardButton('Перезапустить ПК')
        slep = KeyboardButton('Сон ПК')
        markup.add(trnoff, rebt)
        markup.add(slep)
        return markup

    @bot.message_handler(commands=['start'])
    def welc(message):
        bot.send_message(message.chat.id, "Кролик-компутарщик в ваших услугах!", reply_markup=keyboard())



    @bot.message_handler(content_types=['text'])
    def strt(message):
        if message.from_user.id == int(my_id):
            if message.text == 'Раф':
                bot.send_message(message.from_user.id, 'Раф')
        
            elif message.text == 'Выключить ПК':
                bot.send_message(message.from_user.id, 'ПК выключен')
                sleep(1)
                shdw()
        
            elif message.text == 'Перезапустить ПК':
                bot.send_message(message.from_user.id, 'ПК перезапускается')
                sleep(1)
                reb()
        
            elif message.text == 'Сон ПК':
                bot.send_message(message.from_user.id, 'ПК видит сны')
                sleep(1)
                slp()

            else:
                bot.send_message(message.from_user.id, 'Раф?')
            return
        bot.send_message(message.from_user.id, 'Не твой бот. Кыш')
