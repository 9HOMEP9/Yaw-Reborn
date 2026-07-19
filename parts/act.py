import os

def shdw():
    if os.name == 'posix':
        os.system('shutdown -h now')
        return
    elif os.name == 'nt':
        os.system('shutdown /s /t 0')
        return
    return

def slp():
    if os.name == 'posix':
        os.system("systemctl suspend")
        return
    elif os.name == 'nt':
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return
    return

def reb():
    if os.name == 'posix':
        os.system("systemctl reboot")
        return
    elif os.name == 'nt':
        os.system('shutdown /r /t 0')
        return('Выполнено')
    return
