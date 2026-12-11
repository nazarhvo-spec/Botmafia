import os
import qrcode

def make_qr(text):
    """Створює QR-код і зберігає його в output/qr_code.png."""
    os.makedirs("output", exist_ok=True)
    image = qrcode.make(text)
    image.save("output/qr_code.png")
    print("QR-код збережено: output/qr_code.png")
