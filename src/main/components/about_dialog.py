# -*- coding: utf-8 -*-

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QDialog

from main.settings import settings
from main.resource_manager import resource_manager
from main.ui.about_dialog import Ui_about_dialog
from main.i18n.translation_manager import (
    set_widget_title,
    set_widget_text,
    set_widget_html,
)


class AboutDialog(QDialog, Ui_about_dialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.init_ui()
        self.load_translations()

    def init_ui(self):
        logo_path = resource_manager.get_image_path(image_name="logo_512.png")
        logo_pixmap = QPixmap(logo_path)
        if not logo_pixmap.isNull():
            scaled_logo = logo_pixmap.scaled(
                180,
                180,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.logo_label.setPixmap(scaled_logo)

    def load_translations(self):
        set_widget_title(widget=self, key="about.title")
        set_widget_text(widget=self.app_name_label, key="about.app_name")
        set_widget_text(widget=self.description_label, key="about.description")
        # 使用 format_args 传递动态参数，自动注册并在语言切换时更新
        set_widget_text(
            widget=self.version_label,
            key="about.version",
            format_args={"version": settings.version},
        )
        set_widget_html(
            widget=self.dependencies_text_browser, key="about.dependencies_html"
        )
