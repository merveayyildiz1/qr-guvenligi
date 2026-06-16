from typing import Union

import cv2
import numpy as np
from PIL import Image


class QRCodeReadError(Exception):
    pass


def read_qr_code(image: Union[Image.Image, np.ndarray]) -> str:
    if isinstance(image, Image.Image):
        image_array = np.array(image.convert("RGB"))
        image_array = cv2.cvtColor(
            image_array,
            cv2.COLOR_RGB2BGR,
        )

    elif isinstance(image, np.ndarray):
        image_array = image.copy()

    else:
        raise TypeError(
            "Image must be a PIL Image or NumPy array."
        )

    detector = cv2.QRCodeDetector()

    decoded_text, points, _ = detector.detectAndDecode(
        image_array
    )

    if points is None or not decoded_text.strip():
        raise QRCodeReadError(
            "Görselde okunabilir bir QR kod bulunamadı."
        )

    return decoded_text.strip()