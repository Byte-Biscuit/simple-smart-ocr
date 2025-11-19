# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'settings_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog,
    QDoubleSpinBox, QFormLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTabWidget, QVBoxLayout, QWidget)

class Ui_settings_dialog(object):
    def setupUi(self, settings_dialog):
        if not settings_dialog.objectName():
            settings_dialog.setObjectName(u"settings_dialog")
        settings_dialog.setWindowModality(Qt.WindowModality.WindowModal)
        settings_dialog.resize(827, 461)
        self.verticalLayout = QVBoxLayout(settings_dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 6, -1, 20)
        self.settings_tab = QTabWidget(settings_dialog)
        self.settings_tab.setObjectName(u"settings_tab")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(3)
        sizePolicy.setHeightForWidth(self.settings_tab.sizePolicy().hasHeightForWidth())
        self.settings_tab.setSizePolicy(sizePolicy)
        self.general_tab = QWidget()
        self.general_tab.setObjectName(u"general_tab")
        self.horizontalLayout_2 = QHBoxLayout(self.general_tab)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setVerticalSpacing(20)
        self.formLayout.setContentsMargins(-1, 50, -1, -1)
        self.language_label = QLabel(self.general_tab)
        self.language_label.setObjectName(u"language_label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.language_label)

        self.supported_language_combo_box = QComboBox(self.general_tab)
        self.supported_language_combo_box.setObjectName(u"supported_language_combo_box")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.supported_language_combo_box)

        self.enable_proxy_label = QLabel(self.general_tab)
        self.enable_proxy_label.setObjectName(u"enable_proxy_label")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.enable_proxy_label)

        self.enable_proxy_check_box = QCheckBox(self.general_tab)
        self.enable_proxy_check_box.setObjectName(u"enable_proxy_check_box")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.enable_proxy_check_box)

        self.proxy_host_label = QLabel(self.general_tab)
        self.proxy_host_label.setObjectName(u"proxy_host_label")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.proxy_host_label)

        self.proxy_server_line_edit = QLineEdit(self.general_tab)
        self.proxy_server_line_edit.setObjectName(u"proxy_server_line_edit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.proxy_server_line_edit)

        self.support_image_format_label = QLabel(self.general_tab)
        self.support_image_format_label.setObjectName(u"support_image_format_label")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.support_image_format_label)

        self.suport_image_format_list_label = QLabel(self.general_tab)
        self.suport_image_format_list_label.setObjectName(u"suport_image_format_list_label")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.suport_image_format_list_label)

        self.ocr_timeout_seconds_label = QLabel(self.general_tab)
        self.ocr_timeout_seconds_label.setObjectName(u"ocr_timeout_seconds_label")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.ocr_timeout_seconds_label)

        self.ocr_timeout_seconds_double_spin_box = QDoubleSpinBox(self.general_tab)
        self.ocr_timeout_seconds_double_spin_box.setObjectName(u"ocr_timeout_seconds_double_spin_box")
        self.ocr_timeout_seconds_double_spin_box.setDecimals(0)
        self.ocr_timeout_seconds_double_spin_box.setMaximum(300.000000000000000)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ocr_timeout_seconds_double_spin_box)


        self.horizontalLayout_2.addLayout(self.formLayout)

        self.horizontalSpacer_2 = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(1, 3)
        self.horizontalLayout_2.setStretch(2, 1)
        self.settings_tab.addTab(self.general_tab, "")
        self.google_gemini_tab = QWidget()
        self.google_gemini_tab.setObjectName(u"google_gemini_tab")
        self.horizontalLayout_3 = QHBoxLayout(self.google_gemini_tab)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, -1, -1, 9)
        self.horizontalSpacer_3 = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setVerticalSpacing(20)
        self.formLayout_2.setContentsMargins(-1, 50, -1, -1)
        self.set_default_ocr_engine_label = QLabel(self.google_gemini_tab)
        self.set_default_ocr_engine_label.setObjectName(u"set_default_ocr_engine_label")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.set_default_ocr_engine_label)

        self.default_gemini_check_box = QCheckBox(self.google_gemini_tab)
        self.default_gemini_check_box.setObjectName(u"default_gemini_check_box")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.default_gemini_check_box)

        self.gemini_support_llm_label = QLabel(self.google_gemini_tab)
        self.gemini_support_llm_label.setObjectName(u"gemini_support_llm_label")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.gemini_support_llm_label)

        self.gemini_supported_llm_combo_box = QComboBox(self.google_gemini_tab)
        self.gemini_supported_llm_combo_box.setObjectName(u"gemini_supported_llm_combo_box")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.gemini_supported_llm_combo_box)

        self.label_3 = QLabel(self.google_gemini_tab)
        self.label_3.setObjectName(u"label_3")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.gemini_api_key_line_edit = QLineEdit(self.google_gemini_tab)
        self.gemini_api_key_line_edit.setObjectName(u"gemini_api_key_line_edit")
        self.gemini_api_key_line_edit.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.gemini_api_key_line_edit)


        self.horizontalLayout_3.addLayout(self.formLayout_2)

        self.horizontalSpacer_4 = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.horizontalLayout_3.setStretch(0, 1)
        self.horizontalLayout_3.setStretch(1, 3)
        self.horizontalLayout_3.setStretch(2, 1)
        self.settings_tab.addTab(self.google_gemini_tab, "")
        self.baidu_ocr_tab = QWidget()
        self.baidu_ocr_tab.setObjectName(u"baidu_ocr_tab")
        self.horizontalLayout_4 = QHBoxLayout(self.baidu_ocr_tab)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalSpacer_5 = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_5)

        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.formLayout_3.setVerticalSpacing(20)
        self.formLayout_3.setContentsMargins(-1, 50, -1, -1)
        self.set_default_ocr_engine_2_label = QLabel(self.baidu_ocr_tab)
        self.set_default_ocr_engine_2_label.setObjectName(u"set_default_ocr_engine_2_label")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.set_default_ocr_engine_2_label)

        self.default_baidu_check_box = QCheckBox(self.baidu_ocr_tab)
        self.default_baidu_check_box.setObjectName(u"default_baidu_check_box")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.default_baidu_check_box)

        self.label_8 = QLabel(self.baidu_ocr_tab)
        self.label_8.setObjectName(u"label_8")

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_8)

        self.bce_api_key_line_edit = QLineEdit(self.baidu_ocr_tab)
        self.bce_api_key_line_edit.setObjectName(u"bce_api_key_line_edit")
        self.bce_api_key_line_edit.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.bce_api_key_line_edit)

        self.label_5 = QLabel(self.baidu_ocr_tab)
        self.label_5.setObjectName(u"label_5")

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.bce_secret_key_line_edit = QLineEdit(self.baidu_ocr_tab)
        self.bce_secret_key_line_edit.setObjectName(u"bce_secret_key_line_edit")
        self.bce_secret_key_line_edit.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)

        self.formLayout_3.setWidget(2, QFormLayout.ItemRole.FieldRole, self.bce_secret_key_line_edit)


        self.horizontalLayout_4.addLayout(self.formLayout_3)

        self.horizontalSpacer_6 = QSpacerItem(152, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_6)

        self.horizontalLayout_4.setStretch(0, 1)
        self.horizontalLayout_4.setStretch(1, 3)
        self.horizontalLayout_4.setStretch(2, 1)
        self.settings_tab.addTab(self.baidu_ocr_tab, "")

        self.verticalLayout.addWidget(self.settings_tab)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, -1, 0)
        self.horizontalSpacer_7 = QSpacerItem(40, 80, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_7)

        self.setting_save_button = QPushButton(settings_dialog)
        self.setting_save_button.setObjectName(u"setting_save_button")

        self.horizontalLayout.addWidget(self.setting_save_button)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_8)

        self.horizontalLayout.setStretch(0, 6)
        self.horizontalLayout.setStretch(1, 2)
        self.horizontalLayout.setStretch(2, 6)

        self.verticalLayout.addLayout(self.horizontalLayout)

        self.verticalLayout.setStretch(0, 3)
        self.verticalLayout.setStretch(1, 2)

        self.retranslateUi(settings_dialog)

        self.settings_tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(settings_dialog)
    # setupUi

    def retranslateUi(self, settings_dialog):
        settings_dialog.setWindowTitle(QCoreApplication.translate("settings_dialog", u"Settings", None))
        self.language_label.setText(QCoreApplication.translate("settings_dialog", u"\u754c\u9762\u8bed\u8a00", None))
        self.enable_proxy_label.setText(QCoreApplication.translate("settings_dialog", u"\u662f\u5426\u5f00\u542f\u4ee3\u7406", None))
        self.enable_proxy_check_box.setText("")
        self.proxy_host_label.setText(QCoreApplication.translate("settings_dialog", u"\u4ee3\u7406\u670d\u52a1\u5668", None))
        self.support_image_format_label.setText(QCoreApplication.translate("settings_dialog", u"\u652f\u6301\u7684\u56fe\u7247\u683c\u5f0f", None))
        self.suport_image_format_list_label.setText(QCoreApplication.translate("settings_dialog", u"TextLabel", None))
        self.ocr_timeout_seconds_label.setText(QCoreApplication.translate("settings_dialog", u"OCR\u8d85\u65f6\u9608\u503c", None))
        self.settings_tab.setTabText(self.settings_tab.indexOf(self.general_tab), QCoreApplication.translate("settings_dialog", u"General", None))
        self.set_default_ocr_engine_label.setText(QCoreApplication.translate("settings_dialog", u"\u8bbe\u4e3a\u9ed8\u8ba4", None))
        self.default_gemini_check_box.setText("")
        self.gemini_support_llm_label.setText(QCoreApplication.translate("settings_dialog", u"\u6a21\u578b\u540d", None))
        self.label_3.setText(QCoreApplication.translate("settings_dialog", u"API Key", None))
        self.settings_tab.setTabText(self.settings_tab.indexOf(self.google_gemini_tab), QCoreApplication.translate("settings_dialog", u"Google Gemini", None))
        self.set_default_ocr_engine_2_label.setText(QCoreApplication.translate("settings_dialog", u"\u8bbe\u4e3a\u9ed8\u8ba4", None))
        self.default_baidu_check_box.setText("")
        self.label_8.setText(QCoreApplication.translate("settings_dialog", u"API Key", None))
        self.label_5.setText(QCoreApplication.translate("settings_dialog", u"Secret Key", None))
        self.settings_tab.setTabText(self.settings_tab.indexOf(self.baidu_ocr_tab), QCoreApplication.translate("settings_dialog", u"Baidu OCR", None))
        self.setting_save_button.setText(QCoreApplication.translate("settings_dialog", u"Save", None))
    # retranslateUi

