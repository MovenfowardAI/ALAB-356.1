# Requires colorama; install with: python -m pip install colorama

from colorama import Fore, Style, init

init()

print(Fore.GREEN + "Hello! Colorama is working!" + Style.RESET_ALL)
print(Fore.BLUE + "This is my Python Essentials lab." + Style.RESET_ALL)