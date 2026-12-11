from rich.console import Console
from rich.panel import Panel

def show_panel():
    """Виводить оформлену панель у консолі."""
    console = Console()
    console.print(Panel("Бібліотека rich працює!", title="Лаба 4"))
