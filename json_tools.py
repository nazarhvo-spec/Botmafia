import json

def json_example():
    """Перетворює словник у JSON-рядок."""
    student = {"предмет": "Python", "лабораторна": 4, "виконано": True}
    result = json.dumps(student, ensure_ascii=False, indent=2)
    print("Приклад JSON:\n", result)
