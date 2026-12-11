import requests

def check_internet():
    """Перевіряє доступність тестового вебсайту; помилки обробляються."""
    try:
        response = requests.get("https://example.com", timeout=5)
        print("HTTP-запит: статус", response.status_code)
    except requests.RequestException as error:
        print("HTTP-запит не виконано (може не бути інтернету):", error)
