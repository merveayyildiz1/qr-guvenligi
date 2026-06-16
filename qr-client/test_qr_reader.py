from PIL import Image

from qr_reader import QRCodeReadError, read_qr_code


try:
    image = Image.open("sample_qr.png")
    content = read_qr_code(image)

    print("QR kod içeriği:")
    print(content)

except QRCodeReadError as error:
    print(error)

except FileNotFoundError:
    print("sample_qr.png bulunamadı.")