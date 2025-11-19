# -*- coding: utf-8 -*-
from PySide6.QtWidgets import QDialog, QButtonGroup, QMessageBox
from PySide6.QtCore import Qt
from main.ui.settings_dialog import (
    Ui_settings_dialog as UISettingsDialog,
)
from main.qt_util import center_dialog_on_screen, strip_string
from main.settings import settings
from main.i18n.translation_manager import (
    set_widget_title,
    set_widget_text,
    set_widget_tab_text,
    set_language,
    s_tr,
)


class SettingsDialog(QDialog, UISettingsDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.setWindowModality(Qt.ApplicationModal)

        set_widget_title(widget=self, key="settings.title")

        # Default ocr engine action group
        self.ocr_engine_button_group = QButtonGroup(self)
        self.ocr_engine_button_group.setExclusive(True)
        self.ocr_engine_button_group.addButton(self.default_gemini_check_box)
        self.ocr_engine_button_group.addButton(self.default_baidu_check_box)

        # Widget tabs
        set_widget_tab_text(
            widget=self.settings_tab,
            key="settings.general",
            tab_index=0,
        )
        set_widget_tab_text(
            widget=self.settings_tab,
            key="settings.google_gemini",
            tab_index=1,
        )
        set_widget_tab_text(
            widget=self.settings_tab,
            key="settings.baidu_ocr",
            tab_index=2,
        )

        set_widget_text(widget=self.setting_save_button, key="button.save")
        self.setting_save_button.setProperty("class", "primary")

        # General settings
        self.general_settings()
        # Google gemini settings
        self.google_gemini_settings()
        # Baidu OCR settings
        self.baidu_ocr_settings()

        self.setting_save_button.clicked.connect(self.save_setting_handler)

    def baidu_ocr_settings(self):
        set_widget_text(
            widget=self.set_default_ocr_engine_2_label,
            key="label.default_setting",
        )
        self.default_baidu_check_box.setChecked(
            settings.default_ocr_engine == settings.OCR_ENGINE_BCE_BAIDU_API
        )
        self.bce_api_key_line_edit.setText(settings.baidu_api_key)
        self.bce_secret_key_line_edit.setText(settings.baidu_secret_key)

    def google_gemini_settings(self):
        set_widget_text(
            widget=self.set_default_ocr_engine_label,
            key="label.default_setting",
        )
        set_widget_text(
            widget=self.gemini_support_llm_label,
            key="label.model_name",
        )
        self.default_gemini_check_box.setChecked(
            settings.default_ocr_engine == settings.OCR_ENGINE_GOOGLE_GEMINI
        )
        self.gemini_supported_llm_combo_box.addItems(
            settings.google_gemini_supported_llms
        )
        self.gemini_supported_llm_combo_box.setCurrentText(
            settings.google_gemini_default_llm
        )
        self.gemini_api_key_line_edit.setText(settings.google_api_key)

    def save_setting_handler(self):
        # General settings
        settings.proxy_enable = self.enable_proxy_check_box.isChecked()
        settings.proxy_server = self.proxy_server_line_edit.text()
        settings.default_language = self.supported_language_combo_box.currentData()
        settings.ocr_timeout_seconds = self.ocr_timeout_seconds_double_spin_box.value()
        set_language(
            self.supported_language_combo_box.currentData(),
        )

        # Google gemini settings
        if self.default_gemini_check_box.isChecked():
            settings.default_ocr_engine = settings.OCR_ENGINE_GOOGLE_GEMINI
        settings.google_api_key = strip_string(self.gemini_api_key_line_edit.text())
        settings.google_gemini_default_llm = strip_string(
            self.gemini_supported_llm_combo_box.currentText()
        )

        # Baidu OCR settings
        if self.default_baidu_check_box.isChecked():
            settings.default_ocr_engine = settings.OCR_ENGINE_BCE_BAIDU_API
        settings.baidu_api_key = strip_string(self.bce_api_key_line_edit.text())
        settings.baidu_secret_key = strip_string(self.bce_secret_key_line_edit.text())

        settings.save_settings()

        QMessageBox.information(
            self,
            s_tr(key="settings.saved.title"),
            s_tr(key="settings.saved.message"),
            QMessageBox.Ok,
        )

    def general_settings(self):
        set_widget_text(
            widget=self.language_label,
            key="label.interface_language",
        )
        set_widget_text(
            widget=self.support_image_format_label,
            key="label.supported_image_formats",
        )
        set_widget_text(
            widget=self.enable_proxy_label,
            key="label.enable_proxy",
        )
        set_widget_text(
            widget=self.proxy_host_label,
            key="label.proxy_server",
        )
        set_widget_text(
            widget=self.ocr_timeout_seconds_label,
            key="label.ocr_timeout_seconds",
        )

        self.suport_image_format_list_label.setText(
            ", ".join(settings.supported_image_formats)
        )
        for key, text in settings.supported_languages.items():
            self.supported_language_combo_box.addItem(text, key)
        self.supported_language_combo_box.setCurrentText(
            settings.supported_languages[settings.default_language]
        )
        self.enable_proxy_check_box.setChecked(settings.proxy_enable)
        self.proxy_server_line_edit.setText(settings.proxy_server)
        self.enable_proxy_check_box.clicked.connect(
            lambda checked: (self.proxy_server_line_edit.setEnabled(checked),)
        )
        self.proxy_server_line_edit.setEnabled(settings.proxy_enable)
        self.ocr_timeout_seconds_double_spin_box.setValue(settings.ocr_timeout_seconds)

    def view(self):
        self.setWindowTitle(f"Settings")
        center_dialog_on_screen(self)
