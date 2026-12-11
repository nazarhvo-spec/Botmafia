from colorama import init, Fore, Style

def colored_text():
    """Виводить кольоровий текст у терміналі."""
    init(autoreset=True)
    print(Fore.GREEN + "Це зелений текст за допомогою colorama." + Style.RESET_ALL)
