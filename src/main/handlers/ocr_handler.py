# -*- coding: utf-8 -*-
"""
OCR Handler - Manages OCR operations and UI interactions
"""

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QObject
from main.constant import StatusMessageLevel
from main.workers.ocr_worker import OcrWorkerThread
from main.logger_config import log
from main.i18n.translation_manager import s_tr


class OcrHandler(QObject):
    """Handles OCR operations and UI interactions"""

    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.ocr_worker_thread = None

    def start_ocr_image(self, ocr_service, image_path):
        """Start OCR image recognition"""
        if not image_path:
            return

        # Prevent multiple concurrent OCR operations
        if self.ocr_worker_thread and self.ocr_worker_thread.isRunning():
            return

        self.parent_window.image_ocr_button.setEnabled(False)
        self.parent_window.result_tab_widget.setCurrentIndex(0)

        try:
            log.info(f"Starting OCR image recognition: {image_path}")
            self._update_button_style(self.parent_window.image_ocr_button, "")

            self.parent_window.ocr_result_plain_text_edit.setPlainText("")
            self.parent_window.status_bar_message_handler(
                s_tr("status.ocr_processing"), StatusMessageLevel.INFO
            )

            # Create and start worker thread
            self.ocr_worker_thread = OcrWorkerThread(ocr_service, image_path, "image")

            # Connect signals
            self.ocr_worker_thread.result_ready.connect(self._on_ocr_result_ready)
            self.ocr_worker_thread.error_occurred.connect(self._on_ocr_error)
            self.ocr_worker_thread.status_update.connect(self._on_status_update)
            self.ocr_worker_thread.finished.connect(self._on_ocr_finished)

            # Start processing
            self.ocr_worker_thread.start()

        except Exception as e:
            log.error(f"Failed to start OCR thread: {e}", exc_info=True)
            self.parent_window.status_bar_message_handler(
                f"{s_tr(key='status.ocr_error')}: {e}", StatusMessageLevel.ERROR
            )
            self._reset_ocr_button()

    def start_qr_recognition(self, ocr_service, image_path):
        """Start QR code recognition"""
        if not image_path:
            return

        # Prevent multiple concurrent OCR operations
        if self.ocr_worker_thread and self.ocr_worker_thread.isRunning():
            return

        self.parent_window.qr_ocr_button.setEnabled(False)
        self.parent_window.result_tab_widget.setCurrentIndex(0)

        try:
            log.info(f"Starting QR code recognition: {image_path}")
            self._update_button_style(self.parent_window.qr_ocr_button)

            self.parent_window.ocr_result_plain_text_edit.setPlainText("")
            self.parent_window.status_bar_message_handler(
                s_tr(key="status.qr_processing"), StatusMessageLevel.INFO
            )

            # Create and start worker thread
            self.ocr_worker_thread = OcrWorkerThread(ocr_service, image_path, "qr")

            # Connect signals
            self.ocr_worker_thread.result_ready.connect(self._on_qr_result_ready)
            self.ocr_worker_thread.error_occurred.connect(self._on_qr_error)
            self.ocr_worker_thread.status_update.connect(self._on_status_update)
            self.ocr_worker_thread.finished.connect(self._on_qr_finished)

            # Start processing
            self.ocr_worker_thread.start()

        except Exception as e:
            log.error(f"Failed to start QR thread: {e}", exc_info=True)
            self.parent_window.status_bar_message_handler(
                f"{s_tr(key='status.qr_error')}: {e}", StatusMessageLevel.ERROR
            )
            self._reset_qr_button()

    def _on_ocr_result_ready(self, result: str):
        """Handle OCR result in main thread"""
        self.parent_window.status_bar_message_handler(
            s_tr(key="status.ocr_success"), StatusMessageLevel.INFO
        )
        self.parent_window.ocr_result_plain_text_edit.setPlainText(result)
        self._copy_to_clipboard(result)

    def _on_qr_result_ready(self, result: str):
        """Handle QR code result in main thread"""
        self.parent_window.status_bar_message_handler(
            s_tr(key="status.qr_success"), StatusMessageLevel.INFO
        )
        self.parent_window.ocr_result_plain_text_edit.setPlainText(result)
        self._copy_to_clipboard(result)

    def _on_ocr_error(self, error_msg: str):
        """Handle OCR error in main thread"""
        self.parent_window.status_bar_message_handler(
            error_msg, StatusMessageLevel.ERROR
        )

    def _on_qr_error(self, error_msg: str):
        """Handle QR code error in main thread"""
        self.parent_window.status_bar_message_handler(
            error_msg, StatusMessageLevel.ERROR
        )

    def _on_status_update(self, msg: str, level: int):
        """Handle status update in main thread"""
        # Map integer values to StatusMessageLevel enum
        level_mapping = {
            0: StatusMessageLevel.INFO,
            1: StatusMessageLevel.WARNING,
            2: StatusMessageLevel.ERROR,
        }
        status_level = level_mapping.get(level, StatusMessageLevel.INFO)
        self.parent_window.status_bar_message_handler(msg, status_level)

    def _on_ocr_finished(self):
        """Handle OCR thread completion"""
        self._reset_ocr_button()

    def _on_qr_finished(self):
        """Handle QR code thread completion"""
        self._reset_qr_button()

    def _copy_to_clipboard(self, result: str):
        """Copy result to clipboard"""
        clipboard = QApplication.clipboard()
        clipboard.setText(result)
        self.parent_window.status_bar_message_handler(
            s_tr(key="status.result_copied"), StatusMessageLevel.INFO
        )
        log.info(f"Result copied to clipboard: {result[:50]}...")

    def _update_button_style(self, button, style_class=""):
        """Update button style"""
        button.setProperty("class", style_class)
        button.style().unpolish(button)
        button.style().polish(button)
        QApplication.processEvents()

    def _reset_ocr_button(self):
        """Reset OCR button state"""
        self.parent_window.image_ocr_button.setEnabled(True)
        self._update_button_style(self.parent_window.image_ocr_button, "primary")

    def _reset_qr_button(self):
        """Reset QR button state"""
        self.parent_window.qr_ocr_button.setEnabled(True)

    def cancel_operations(self):
        """Cancel any running OCR operation"""
        if self.ocr_worker_thread and self.ocr_worker_thread.isRunning():
            self.ocr_worker_thread.cancel()
