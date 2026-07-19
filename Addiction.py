import subprocess
import sys
import os

def install_dependencies():
    print("Начинаю установку зависимостей...")
    print("=" * 50)

    print("Устанавливаю telebot...")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyTelegramBotAPI'])
    
    print("Устанавливаю pystray...")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pystray'])
    
    print("Устанавливаю Pillow...")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'Pillow'])

    try:
        import tkinter
        print("✓ tkinter уже установлен")
    except ImportError:
        print("⚠ tkinter не найден!")
        if sys.platform.startswith('linux'):
            print("Устанавливаю tkinter для Linux...")
            subprocess.check_call(['sudo', 'apt-get', 'install', '-y', 'python3-tk'])
    
    print("=" * 50)
    print("✅ Все зависимости успешно установлены!")
    print("=" * 50)
if __name__ == '__main__':
    install_dependencies()
