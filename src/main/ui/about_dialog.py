# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'about_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QSizePolicy, QTextBrowser, QVBoxLayout, QWidget)

class Ui_about_dialog(object):
    def setupUi(self, about_dialog):
        if not about_dialog.objectName():
            about_dialog.setObjectName(u"about_dialog")
        about_dialog.setWindowModality(Qt.WindowModality.WindowModal)
        about_dialog.resize(600, 400)
        self.horizontalLayout = QHBoxLayout(about_dialog)
        self.horizontalLayout.setSpacing(20)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(15, 15, 15, 15)
        self.logo_label = QLabel(about_dialog)
        self.logo_label.setObjectName(u"logo_label")
        self.logo_label.setMinimumSize(QSize(200, 0))
        self.logo_label.setMaximumSize(QSize(200, 16777215))
        self.logo_label.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.logo_label.setMargin(10)

        self.horizontalLayout.addWidget(self.logo_label)

        self.info_layout = QVBoxLayout()
        self.info_layout.setSpacing(10)
        self.info_layout.setObjectName(u"info_layout")
        self.app_name_label = QLabel(about_dialog)
        self.app_name_label.setObjectName(u"app_name_label")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.app_name_label.setFont(font)

        self.info_layout.addWidget(self.app_name_label)

        self.version_label = QLabel(about_dialog)
        self.version_label.setObjectName(u"version_label")

        self.info_layout.addWidget(self.version_label)

        self.description_label = QLabel(about_dialog)
        self.description_label.setObjectName(u"description_label")
        self.description_label.setWordWrap(True)

        self.info_layout.addWidget(self.description_label)

        self.dependencies_text_browser = QTextBrowser(about_dialog)
        self.dependencies_text_browser.setObjectName(u"dependencies_text_browser")
        self.dependencies_text_browser.setMinimumSize(QSize(300, 0))
        self.dependencies_text_browser.setOpenExternalLinks(True)

        self.info_layout.addWidget(self.dependencies_text_browser)


        self.horizontalLayout.addLayout(self.info_layout)


        self.retranslateUi(about_dialog)

        QMetaObject.connectSlotsByName(about_dialog)
    # setupUi

    def retranslateUi(self, about_dialog):
        about_dialog.setWindowTitle(QCoreApplication.translate("about_dialog", u"About", None))
        self.logo_label.setText(QCoreApplication.translate("about_dialog", u"Logo", None))
        self.app_name_label.setText(QCoreApplication.translate("about_dialog", u"Simple Smart OCR", None))
        self.version_label.setText(QCoreApplication.translate("about_dialog", u"Version 1.0.0", None))
        self.description_label.setText(QCoreApplication.translate("about_dialog", u"A powerful OCR tool with smart features", None))
    # retranslateUi

