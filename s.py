import random
import string
import time
import sys
from colorama import init, Fore, Style
import pyperclip

# Инициализация колорамы
init(autoreset=True)

def animated_gen(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    spinner = ['|', '/', '-', '\\']
    
    print(f"{Fore.CYAN}Инициализация протокола генерации...")
    time.sleep(0.5)
    
    # Эффект подбора символов
    for i in range(20):  # Количество итераций анимации
        random_pass = ''.join(random.choice(chars) for _ in range(length))
        char_spin = spinner[i % len(spinner)]
        
        # \r возвращает каретку в начало строки, чтобы текст обновлялся на месте
        sys.stdout.write(f"\r{Fore.YELLOW}{char_spin} {Fore.WHITE}ПОДБОР: {Fore.MAGENTA}{random_pass}")
        sys.stdout.flush()
        time.sleep(0.1)
    
    # Финальный пароль
    final_password = ''.join(random.choice(chars) for _ in range(length))
    
    # Красивый финал
    print(f"\n\n{Fore.GREEN}{Style.BRIGHT}[ГОТОВО] Пароль успешно сгенерирован и скопирован:")
    print(f"{Fore.BLACK}{Style.BRIGHT}----------------------------")
    print(f"{Fore.YELLOW} >>> {Style.BRIGHT}{final_password} {Fore.YELLOW}<<<")
    pyperclip.copy(final_password)
    print(f"{Fore.BLACK}{Style.BRIGHT}----------------------------")

if __name__ == "__main__":
    try:
        size = input(f"{Fore.CYAN}Введите длину пароля (по умолчанию 12): ")
        size = int(size) if size.isdigit() else 12
        animated_gen(size)
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Процесс прерван.")
