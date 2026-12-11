from datetime import datetime

def show_time():
    """Виводить поточну дату та час."""
    print("Поточна дата й час:", datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
