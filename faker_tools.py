from faker import Faker

def fake_person():
    """Генерує демонстраційні вигадані дані."""
    fake = Faker("uk_UA")
    print("Вигадане ім'я:", fake.name())
    print("Вигадане місто:", fake.city())
