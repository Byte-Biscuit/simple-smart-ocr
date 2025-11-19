# -*- coding: utf-8 -*-
"""
OCR Worker Thread Module - Handles OCR operations in background
"""

from PySide6.QtCore import QThread, Signal
from main.constant import StatusMessageLevel
from main.logger_config import log
from main.i18n.translation_manager import s_tr


class OcrWorkerThread(QThread):
    """OCR worker thread to prevent UI freezing"""

    result_ready = Signal(str)  # OCR result signal
    error_occurred = Signal(str)  # Error signal
    status_update = Signal(str, int)  # Status update signal (message, level)

    def __init__(self, ocr_service, image_path, ocr_type="image"):
        super().__init__()
        self.ocr_service = ocr_service
        self.image_path = image_path
        self.ocr_type = ocr_type  # "image" or "qr"
        self.is_cancelled = False

    def run(self):
        """Run OCR processing in background thread"""
        try:
            if self.is_cancelled:
                return

            def status_callback(msg, level=StatusMessageLevel.INFO):
                if not self.is_cancelled:
                    self.status_update.emit(
                        msg, level.value if hasattr(level, "value") else 0
                    )

            if self.ocr_type == "image":
                result = self.ocr_service.ocr_image(
                    image_path=self.image_path, status_callback=status_callback
                )
            else:  # qr code
                result = self.ocr_service.ocr_qr_code(
                    image_path=self.image_path, status_callback=status_callback
                )

            if not self.is_cancelled and result:
                self.result_ready.emit(result)
            elif not self.is_cancelled:
                error_key = (
                    "status.ocr_failed"
                    if self.ocr_type == "image"
                    else "status.qr_failed"
                )
                self.error_occurred.emit(s_tr(key=error_key))

        except Exception as e:
            if not self.is_cancelled:
                log.error(f"OCR {self.ocr_type} recognition error: {e}", exc_info=True)
                error_key = (
                    "status.ocr_error"
                    if self.ocr_type == "image"
                    else "status.qr_error"
                )
                self.error_occurred.emit(f"{s_tr(key=error_key)}: {e}")

    def cancel(self):
        """Cancel the OCR operation"""
        self.is_cancelled = True
        self.quit()
        self.wait()
