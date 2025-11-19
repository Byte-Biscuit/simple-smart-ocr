# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QMainWindow, QMenu, QMenuBar,
    QPlainTextEdit, QPushButton, QSizePolicy, QSpacerItem,
    QSplitter, QStatusBar, QTabWidget, QTreeView,
    QVBoxLayout, QWidget)

class Ui_main_window(object):
    def setupUi(self, main_window):
        if not main_window.objectName():
            main_window.setObjectName(u"main_window")
        main_window.setWindowModality(Qt.WindowModality.NonModal)
        main_window.resize(1024, 668)
        self.actionOpen = QAction(main_window)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionSave = QAction(main_window)
        self.actionSave.setObjectName(u"actionSave")
        self.menu_action_exit = QAction(main_window)
        self.menu_action_exit.setObjectName(u"menu_action_exit")
        self.actiondisange = QAction(main_window)
        self.actiondisange.setObjectName(u"actiondisange")
        self.lang_chinese_action_menu_item = QAction(main_window)
        self.lang_chinese_action_menu_item.setObjectName(u"lang_chinese_action_menu_item")
        self.lang_chinese_action_menu_item.setCheckable(True)
        self.lang_english_action_menu_item = QAction(main_window)
        self.lang_english_action_menu_item.setObjectName(u"lang_english_action_menu_item")
        self.lang_english_action_menu_item.setCheckable(True)
        self.settings_action_menu_item = QAction(main_window)
        self.settings_action_menu_item.setObjectName(u"settings_action_menu_item")
        self.exit_action_menu_item = QAction(main_window)
        self.exit_action_menu_item.setObjectName(u"exit_action_menu_item")
        self.prj_home_menu_item_action = QAction(main_window)
        self.prj_home_menu_item_action.setObjectName(u"prj_home_menu_item_action")
        self.about_menu_item_action = QAction(main_window)
        self.about_menu_item_action.setObjectName(u"about_menu_item_action")
        self.centralwidget = QWidget(main_window)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_3 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.main_splitter = QSplitter(self.centralwidget)
        self.main_splitter.setObjectName(u"main_splitter")
        self.main_splitter.setOrientation(Qt.Orientation.Horizontal)
        self.main_splitter.setHandleWidth(3)
        self.layoutWidget = QWidget(self.main_splitter)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.verticalLayout_left_2 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_left_2.setObjectName(u"verticalLayout_left_2")
        self.verticalLayout_left_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.choose_folder_button = QPushButton(self.layoutWidget)
        self.choose_folder_button.setObjectName(u"choose_folder_button")
        self.choose_folder_button.setCursor(QCursor(Qt.CursorShape.OpenHandCursor))
        self.choose_folder_button.setStyleSheet(u"")

        self.verticalLayout.addWidget(self.choose_folder_button)

        self.image_folder_view_label = QLabel(self.layoutWidget)
        self.image_folder_view_label.setObjectName(u"image_folder_view_label")
        self.image_folder_view_label.setAutoFillBackground(False)
        self.image_folder_view_label.setFrameShape(QFrame.Shape.NoFrame)
        self.image_folder_view_label.setFrameShadow(QFrame.Shadow.Sunken)
        self.image_folder_view_label.setLineWidth(2)
        self.image_folder_view_label.setMidLineWidth(1)
        self.image_folder_view_label.setScaledContents(False)

        self.verticalLayout.addWidget(self.image_folder_view_label)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 1)

        self.verticalLayout_left_2.addLayout(self.verticalLayout)

        self.tree_view = QTreeView(self.layoutWidget)
        self.tree_view.setObjectName(u"tree_view")

        self.verticalLayout_left_2.addWidget(self.tree_view)

        self.verticalLayout_left_2.setStretch(0, 1)
        self.verticalLayout_left_2.setStretch(1, 8)
        self.main_splitter.addWidget(self.layoutWidget)
        self.view_splitter = QSplitter(self.main_splitter)
        self.view_splitter.setObjectName(u"view_splitter")
        self.view_splitter.setOrientation(Qt.Orientation.Vertical)
        self.image_view_label = QLabel(self.view_splitter)
        self.image_view_label.setObjectName(u"image_view_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.image_view_label.sizePolicy().hasHeightForWidth())
        self.image_view_label.setSizePolicy(sizePolicy)
        self.image_view_label.setMinimumSize(QSize(0, 0))
        self.image_view_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_view_label.setMargin(10)
        self.view_splitter.addWidget(self.image_view_label)
        self.layoutWidget1 = QWidget(self.view_splitter)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.verticalLayout1 = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout1.setObjectName(u"verticalLayout1")
        self.verticalLayout1.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.image_ocr_button = QPushButton(self.layoutWidget1)
        self.image_ocr_button.setObjectName(u"image_ocr_button")

        self.horizontalLayout.addWidget(self.image_ocr_button)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.qr_ocr_button = QPushButton(self.layoutWidget1)
        self.qr_ocr_button.setObjectName(u"qr_ocr_button")

        self.horizontalLayout.addWidget(self.qr_ocr_button)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.horizontalLayout.setStretch(0, 3)
        self.horizontalLayout.setStretch(1, 2)
        self.horizontalLayout.setStretch(2, 1)
        self.horizontalLayout.setStretch(3, 2)
        self.horizontalLayout.setStretch(4, 3)

        self.verticalLayout1.addLayout(self.horizontalLayout)

        self.result_tab_widget = QTabWidget(self.layoutWidget1)
        self.result_tab_widget.setObjectName(u"result_tab_widget")
        self.orc_result_tab = QWidget()
        self.orc_result_tab.setObjectName(u"orc_result_tab")
        self.horizontalLayout_2 = QHBoxLayout(self.orc_result_tab)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.ocr_result_plain_text_edit = QPlainTextEdit(self.orc_result_tab)
        self.ocr_result_plain_text_edit.setObjectName(u"ocr_result_plain_text_edit")

        self.horizontalLayout_2.addWidget(self.ocr_result_plain_text_edit)

        self.result_tab_widget.addTab(self.orc_result_tab, "")
        self.orc_logs_tab = QWidget()
        self.orc_logs_tab.setObjectName(u"orc_logs_tab")
        self.horizontalLayout_4 = QHBoxLayout(self.orc_logs_tab)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.ocr_sys_log_plain_text_edit = QPlainTextEdit(self.orc_logs_tab)
        self.ocr_sys_log_plain_text_edit.setObjectName(u"ocr_sys_log_plain_text_edit")

        self.horizontalLayout_4.addWidget(self.ocr_sys_log_plain_text_edit)

        self.result_tab_widget.addTab(self.orc_logs_tab, "")

        self.verticalLayout1.addWidget(self.result_tab_widget)

        self.view_splitter.addWidget(self.layoutWidget1)
        self.main_splitter.addWidget(self.view_splitter)

        self.horizontalLayout_3.addWidget(self.main_splitter)

        main_window.setCentralWidget(self.centralwidget)
        self.menu_bar = QMenuBar(main_window)
        self.menu_bar.setObjectName(u"menu_bar")
        self.menu_bar.setGeometry(QRect(0, 0, 1024, 33))
        self.file_menu = QMenu(self.menu_bar)
        self.file_menu.setObjectName(u"file_menu")
        self.choose_language_menu_item = QMenu(self.file_menu)
        self.choose_language_menu_item.setObjectName(u"choose_language_menu_item")
        self.help_menu = QMenu(self.menu_bar)
        self.help_menu.setObjectName(u"help_menu")
        main_window.setMenuBar(self.menu_bar)
        self.status_bar = QStatusBar(main_window)
        self.status_bar.setObjectName(u"status_bar")
        main_window.setStatusBar(self.status_bar)

        self.menu_bar.addAction(self.file_menu.menuAction())
        self.menu_bar.addAction(self.help_menu.menuAction())
        self.file_menu.addAction(self.choose_language_menu_item.menuAction())
        self.file_menu.addAction(self.settings_action_menu_item)
        self.file_menu.addAction(self.exit_action_menu_item)
        self.choose_language_menu_item.addAction(self.lang_chinese_action_menu_item)
        self.choose_language_menu_item.addAction(self.lang_english_action_menu_item)
        self.help_menu.addAction(self.prj_home_menu_item_action)
        self.help_menu.addAction(self.about_menu_item_action)

        self.retranslateUi(main_window)

        self.result_tab_widget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(main_window)
    # setupUi

    def retranslateUi(self, main_window):
        main_window.setWindowTitle(QCoreApplication.translate("main_window", u"Simple Smart OCR[\u8f7b\u677eOCR\u52a9\u624b]", None))
        self.actionOpen.setText(QCoreApplication.translate("main_window", u"Open", None))
        self.actionSave.setText(QCoreApplication.translate("main_window", u"Save", None))
        self.menu_action_exit.setText(QCoreApplication.translate("main_window", u"close", None))
        self.actiondisange.setText(QCoreApplication.translate("main_window", u"disange ", None))
        self.lang_chinese_action_menu_item.setText(QCoreApplication.translate("main_window", u"\u4e2d\u6587", None))
        self.lang_english_action_menu_item.setText(QCoreApplication.translate("main_window", u"English", None))
        self.settings_action_menu_item.setText(QCoreApplication.translate("main_window", u"Settings", None))
        self.exit_action_menu_item.setText(QCoreApplication.translate("main_window", u"Exit", None))
        self.prj_home_menu_item_action.setText(QCoreApplication.translate("main_window", u"ProjectHome", None))
        self.about_menu_item_action.setText(QCoreApplication.translate("main_window", u"About", None))
        self.choose_folder_button.setText(QCoreApplication.translate("main_window", u"\u9009\u62e9\u6587\u4ef6\u5939", None))
        self.image_folder_view_label.setText("")
        self.image_view_label.setText(QCoreApplication.translate("main_window", u"\u56fe\u7247\u9884\u89c8", None))
        self.image_ocr_button.setText(QCoreApplication.translate("main_window", u"OCR\u8bc6\u522b", None))
        self.qr_ocr_button.setText(QCoreApplication.translate("main_window", u"\u4e8c\u7ef4\u7801\u8bc6\u522b", None))
        self.result_tab_widget.setTabText(self.result_tab_widget.indexOf(self.orc_result_tab), QCoreApplication.translate("main_window", u"\u8bc6\u522b\u7ed3\u679c", None))
        self.result_tab_widget.setTabText(self.result_tab_widget.indexOf(self.orc_logs_tab), QCoreApplication.translate("main_window", u"\u5904\u7406\u65e5\u5fd7", None))
        self.file_menu.setTitle(QCoreApplication.translate("main_window", u"File", None))
        self.choose_language_menu_item.setTitle(QCoreApplication.translate("main_window", u"Language", None))
        self.help_menu.setTitle(QCoreApplication.translate("main_window", u"Help", None))
    # retranslateUi

