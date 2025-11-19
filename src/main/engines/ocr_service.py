# -*- coding: utf-8 -*-
from pathlib import Path
from main.engines.google_gemini_ocr_engine import GeminiOcrEngine
from main.engines.bce_ocr_engine import BaiduOcrEngine
from main.engines.qr_code_ocr_engine import QrCodeOcrEngine
from main.settings import settings
from main.logger_config import log


class OcrService:
    def __init__(self):
        # Use engine keys from settings
        self.engine_key_map = {
            settings.OCR_ENGINE_GOOGLE_GEMINI: GeminiOcrEngine(),
            settings.OCR_ENGINE_BCE_BAIDU_API: BaiduOcrEngine(),
        }
        self.qr_engine = QrCodeOcrEngine()

    def get_engine_order(self):
        # Use the first element of the tuple as engine key
        default = settings.default_ocr_engine
        all_keys = settings.ocr_engines.keys()
        order = []
        if default in all_keys:
            order = [default] + [k for k in all_keys if k != default]
        else:
            order = all_keys
        return order

    def ocr_image(self, image_path: Path, status_callback=None) -> str:
        """
        OCR image recognition, try default engine first, fallback to others (excluding QR engine).
        :param image_path: image file path
        :param status_callback: status bar callback function, param: str
        :return: recognized text
        """
        for idx, engine_key in enumerate(self.get_engine_order()):
            status_callback(f"Using {engine_key} engine to recognize image...")
            engine = self.engine_key_map[engine_key]
            engin_name = settings.ocr_engines[engine_key]
            msg = f"Using {engin_name} engine to recognize image..."
            if status_callback:
                status_callback(msg)
            log.info(msg)
            result = engine.ocr(image_path)
            if result:
                msg = f"{engin_name} recognition succeeded"
                if status_callback:
                    status_callback(msg)
                log.info(msg)
                return result
            else:
                msg = f"{engin_name} recognition failed"
                if status_callback:
                    status_callback(msg)
                log.info(msg)
        msg = "All OCR engines failed"
        if status_callback:
            status_callback(msg)
        log.info(msg)
        return ""

    def ocr_qr_code(self, image_path: Path, status_callback=None) -> str:
        """
        Only recognize QR code images.
        :param image_path: image file path
        :param status_callback: status bar callback function, param: str
        :return: recognized text
        """
        msg = "Using QR code engine to recognize image..."
        if status_callback:
            status_callback(msg)
        log.info(msg)
        result = self.qr_engine.ocr(image_path)
        if result:
            msg = "QR code recognition succeeded"
            if status_callback:
                status_callback(msg)
            log.info(msg)
        else:
            msg = "QR code recognition failed"
            if status_callback:
                status_callback(msg)
            log.info(msg)
        return result
