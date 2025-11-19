# -*- coding: utf-8 -*-
from PySide6.QtWidgets import QDialog
from PySide6.QtCore import Qt
from pathlib import Path
from main.logger_config import log
from main.ui.image_view_dialog import Ui_image_view_dialog as Ui_ImageViewDialog
from main.qt_util import center_dialog_on_screen, load_scaled_pixmap


class ImageViewDialog(QDialog, Ui_ImageViewDialog):

    def __init__(self, parent=None):
        super(ImageViewDialog, self).__init__(parent)
        self.setupUi(self)
        self.setWindowModality(Qt.ApplicationModal)
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.image_view_label.setProperty("class", "image")

    def view_image(self, image_path: Path):
        """
        Display image with high quality settings
        Args:
            image_path (Path): Path to the image file
        """
        if not image_path or not image_path.exists():
            return
        self.setWindowTitle(f"Image Viewer - {image_path}")
        center_dialog_on_screen(self)
        pixmap = load_scaled_pixmap(
            image_path=image_path, target_size=self.image_view_label.size()
        )
        if pixmap:
            self.image_view_label.setPixmap(pixmap)
        else:
            self.image_view_label.setText("Failed to load image")

    def closeEvent(self, event):
        """
        Override closeEvent to hide the dialog instead of deleting it.
        """
        event.ignore()
        self.hide()
