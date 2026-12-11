from datetime_tools import show_time
from random_tools import random_number
from math_tools import calculate
from os_tools import show_directory
from json_tools import json_example
from requests_tools import check_internet
from rich_tools import show_panel
from colorama_tools import colored_text
from pyfiglet_tools import banner
from qrcode_tools import make_qr
from pillow_tools import create_image
from faker_tools import fake_person
from emoji_tools import show_emoji
from cowsay_tools import say_hello
from art_tools import show_art

def main():
    print("\n=== Лабораторна робота №4 ===")
    show_time()
    random_number()
    calculate(25)
    show_directory()
    json_example()
    check_internet()
    show_panel()
    colored_text()
    banner()
    make_qr("Лабораторна робота №4")
    create_image()
    fake_person()
    show_emoji()
    say_hello()
    show_art()
    print("\nГотово! Деякі функції створюють файли в папці output/.")

if __name__ == "__main__":
    main()
