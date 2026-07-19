import tkinter as tk
import threading
from parts.bot import *
from tkinter import messagebox
from PIL import Image
import pystray
from pystray import MenuItem as item
import os


button_text = ('Запустить Бота', 'Остановить Бота')
started = False
tray_icon = None

def file_meneg(frst, secnd, thrd, act):
    if act == 'start':
        try:
            with open('dump', 'r+', encoding='utf-8') as f:
                if f.readlines() == []:
                    f.write(f'{frst}\n{secnd}\n{thrd}')
                    return
        except:
            with open('dump', 'w+', encoding='utf-8') as f:
                f.write(f'{frst}\n{secnd}\n{thrd}')
                return
    
    elif act == 'write':
        with open('dump', 'r+', encoding='utf-8') as f:
            f.seek(0)
            f.write(f'{frst}\n{secnd}\n{thrd}')
            return
    
    elif act == 'send':
        with open('dump', 'r+', encoding='utf-8') as f:
            f.seek(0)
            lines = f.readlines()
            return (lines[0].strip(), lines[1].strip(), lines[2].strip())

    else:
        messagebox.showerror("Ошибка", "Бля, хз, перезапусти")

def vis():
    global tray_icon, started
    
    file_meneg('bot_token', 'user_id', 'PROXY_URL', 'start')

    root = tk.Tk()
    root.geometry("300x320")
    root.title("Yaw Reborn")
    root.configure(bg="#2b2b2b")
    root.resizable(False, False)
    root.iconbitmap("icon.ico")

    button_text_string = tk.StringVar(value=button_text[0])
    entry_token = tk.Entry(root, width=30)
    entry_id = tk.Entry(root, width=30)
    entry_url = tk.Entry(root, width=30)

    def get_text():
        global bot_token, user_id, proxy_url
        proxy_url = entry_url.get()
        bot_token = entry_token.get()
        user_id = entry_id.get()
        return (bot_token, user_id, proxy_url)

    def button_click():
        global started, pices
        
        if started == True:
            bot_start(False, 0, 0, 0)
            started = False
            button_text_string.set(button_text[0])
            
        else:
            text_before = get_text()
            file_meneg(text_before[0], text_before[1], text_before[2], 'write')
            text_now = file_meneg(0, 0, 0, 'send')
            if (text_before[0] != '' and text_before[0] != 'bot_token' and 
                text_before[1] != '' and text_before[1] != 'user_id' and 
                text_before[2] != '' and text_before[2] != 'PROXY_URL'):
                thread = threading.Thread(target=bot_start, args=(True, text_now[0], text_now[1], text_now[2]), daemon=True)
                thread.start()
                started = True
                button_text_string.set(button_text[1])

            else:
                messagebox.showerror("Ошибка", "Введите:\nТокен бота\nСвой айди!\nURL CloudFlare Works!")
    
    def hide_to_tray():
        global tray_icon
        root.withdraw()
        
        if tray_icon is not None:
            try:
                if hasattr(tray_icon, '_thread') and tray_icon._thread.is_alive():
                    return
            except:
                pass
            try:
                tray_icon.stop()
            except:
                pass
            tray_icon = None

        if os.path.exists("icon.ico"):
            image = Image.open("icon.ico")
        else:
            image = Image.new('RGB', (64, 64), color='#1f538d')
        
        tray_menu = (
            item('Показать', show_window),
            item('Выход', quit_app)
        )
        
        tray_icon = pystray.Icon(
            "YawReborn",
            image,
            "Yaw Reborn",
            tray_menu
        )
        
        threading.Thread(target=tray_icon.run, daemon=True).start()

    def show_window(icon, item):
        global tray_icon
        if tray_icon is not None:
            try:
                tray_icon.stop()
            except:
                pass
            tray_icon = None
        root.deiconify()
        root.lift()
        root.focus_force()

    def quit_app(icon, item):
        global tray_icon, started
        if started:
            bot_start(False, 0, 0, 0)
            started = False
        if tray_icon is not None:
            try:
                tray_icon.stop()
            except:
                pass
            tray_icon = None
        root.quit()
        root.destroy()

    button = tk.Button(
        root,
        textvariable=button_text_string,
        command=button_click,
        bg="#1f538d",
        fg="white",
        font=('Arial', 14),
        activebackground="#14375e",
        activeforeground="white",
        bd=0,
        padx=50,
        pady=20,
    )
    button.pack(pady=15)

    text_now = file_meneg(0, 0, 0, 'send')

    label_token = tk.Label(root,
    text='Введите Токен Бота',
    font=('Arial', 14),
    bg='#2b2b2b',
    fg='white'
    )
    label_token.pack(pady=5)

    entry_token.pack(pady=5)
    entry_token.insert(0, text_now[0])

    label_token = tk.Label(root,
    text='Введите Ваш ID',
    font=('Arial', 14),
    bg='#2b2b2b',
    fg='white'
    )
    label_token.pack(pady=5)

    entry_id.pack(pady=5)
    entry_id.insert(0, text_now[1])

    label_url = tk.Label(root,
    text='Введите Ваш CFWorkers',
    font=('Arial', 14),
    bg='#2b2b2b',
    fg='white'
    )
    label_url.pack(pady=5)
    
    entry_url.pack(pady=5)
    entry_url.insert(0, text_now[2])

    

    root.protocol('WM_DELETE_WINDOW', hide_to_tray)

    root.mainloop()