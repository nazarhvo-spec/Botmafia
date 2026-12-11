import os
from PIL import Image, ImageDraw

def create_image():
    """Створює просте зображення за допомогою Pillow."""
    os.makedirs("output", exist_ok=True)
    image = Image.new("RGB", (500, 180), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 490, 170), outline="blue", width=4)
    draw.text((35, 70), "Python Lab 4", fill="black")
    image.save("output/lab_image.png")
    print("Зображення збережено: output/lab_image.png")
