import os

def show_directory():
    """Показує поточну папку та кількість файлів у ній."""
    print("Поточна папка:", os.getcwd())
    print("Кількість елементів у папці:", len(os.listdir(".")))
