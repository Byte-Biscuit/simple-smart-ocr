# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image
from main.logger_config import log

try:
    from pyzbar.pyzbar import decode, ZBarSymbol
except ImportError:
    decode = None
    ZBarSymbol = None
    log.error("pyzbar not installed. Please install pyzbar and Pillow.")


class QrCodeOcrEngine:
    """
    Local QR code recognition engine
    """

    def __init__(self):
        if decode is None:
            raise ImportError(
                "pyzbar is not installed. Please install pyzbar and Pillow."
            )

    def ocr(self, image_path: Path) -> str:
        """
        Recognize all QR codes in the image and return their content as a single string (joined by newlines)
        :param image_path: image file path
        :return: str, all QR code contents joined by newlines
        """
        try:
            img = Image.open(image_path)
            results = decode(img, symbols=[ZBarSymbol.QRCODE])
            contents = []
            for qr in results:
                try:
                    contents.append(qr.data.decode("utf-8"))
                except Exception:
                    contents.append(str(qr.data))
            text = "\n".join(contents)
            log.info(f"QR code recognition result: {text}")
            return text
        except Exception as e:
            log.error(f"QR code recognition failed: {e}")
            return ""


if __name__ == "__main__":
    engine = QrCodeOcrEngine()
    image_path = Path("D:/MyCaptures/Weixin Image_20250414094842.png")
    result = engine.ocr(image_path)
    print(result)
