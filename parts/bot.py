import telebot as tg
from time import sleep
from parts.body import *
import threading
from tkinter import messagebox

bot = None 
is_running = False

def bot_start(act, token, id, PROXY_URL):
    global bot, is_running
    if act == True:
        if is_running:
            return
            
        is_running = True
        thread = threading.Thread(target=run_bot, args=(token, id, PROXY_URL), daemon=True)
        thread.start()
    
    else:
        is_running = False
        if bot:
            try:
                bot.stop_polling()
                bot = None
            except Exception as e:
                messagebox.showerror("Ошибка", f"{e}")

def run_bot(token, id, PROXY_URL):
    global bot
    tg.apihelper.API_URL = PROXY_URL + "bot{0}/{1}"

    bot = tg.TeleBot(token)

    body_bot(bot, id)

    while is_running:
        try:
            bot.polling(non_stop=True, timeout=20, long_polling_timeout=20)
        except Exception as e:
            if not is_running:
                break
            sleep(5)