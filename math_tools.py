import math

def calculate(number):
    """Показує квадратний корінь і факторіал невеликого числа."""
    print(f"Квадратний корінь з {number}: {math.sqrt(number):.2f}")
    print(f"{number}! =", math.factorial(number))
