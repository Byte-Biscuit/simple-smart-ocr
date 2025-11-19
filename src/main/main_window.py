# -*- coding: utf-8 -*-
import webbrowser
from pathlib import Path
from shiboken6 import isValid
from PySide6.QtWidgets import QMainWindow, QFileDialog, QApplication
from PySide6.QtCore import QEvent, Qt, QModelIndex
from PySide6.QtGui import (
    QIcon,
    QStandardItemModel,
    QMouseEvent,
    QActionGroup,
)
from main.material_icons import MaterialIcons
from main.settings import settings
from main.ui.main_window import Ui_main_window as Ui_MainWindow
from main.qt_util import truncate_text_for_widget, load_scaled_pixmap
from main.components.image_view_dialog import ImageViewDialog
from main.components.settings_dialog import SettingsDialog
from main.components.about_dialog import AboutDialog
from main.model import FileItem
from main.logger_config import log, QtLogSignalHandler, log_config
from main.file_watcher import FileWatcher
from main.engines.ocr_service import OcrService
from main.constant import StatusMessageLevel
from main.resource_manager import resource_manager
from main.i18n.translation_manager import (
    set_widget_title,
    set_widget_text,
    set_widget_tab_text,
    set_widget_status_message,
    set_language,
    s_tr,
)
from main.managers.file_tree_manager import FileTreeManager
from main.handlers.ocr_handler import OcrHandler


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(
        self,
        parent=None,
    ):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)
        self._init_ui()
        self._init_managers()
        self._init_ocr_service()
        self._init_file_monitoring()
        self._init_target_path()

    def _init_ui(self):
        """Initialize UI components"""
        set_widget_title(widget=self, key="app.title")
        # Main window
        self.installEventFilter(self)
        self.setWindowIcon(
            QIcon(Path(resource_manager.get_ui_path() / "logo_512.png").as_posix())
        )

        # Layout splitter
        self.main_splitter.setStretchFactor(0, 1)
        self.main_splitter.setStretchFactor(1, 4)
        self.main_splitter.installEventFilter(self)
        self.view_splitter.setStretchFactor(0, 1)
        self.view_splitter.setStretchFactor(1, 1)
        self.view_splitter.installEventFilter(self)

        # Image path label
        self.image_folder_view_label.setCursor(Qt.CursorShape.PointingHandCursor)
        self.image_folder_view_label.installEventFilter(self)
        # Adjust left padding for image folder view label
        self.image_folder_view_label.setContentsMargins(2, 0, 0, 0)
        self.image_folder_view_label.setStyleSheet(
            """
                padding-left: 2px;
                padding-right: 0px;
            """
        )

        # Image thumbnail view
        set_widget_text(
            widget=self.image_view_label,
            key="label.image_preview",
            default="Image Preview",
        )
        self.image_view_label.setProperty("class", "image")
        self.image_view_label.setTextFormat(Qt.TextFormat.AutoText)
        self.image_view_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_view_label.setCursor(Qt.CursorShape.PointingHandCursor)
        self.image_view_label.installEventFilter(self)

        self.image_view_dialog = ImageViewDialog(self)

        # Buttons
        self._init_buttons()

        # Tree view
        self.tree_view.installEventFilter(self)
        self.tree_view.viewport().installEventFilter(self)

        # Tab widget
        self._init_tab_widget()

        # Dialogs
        self.settings_dialog = SettingsDialog(self)
        self.about_dialog = AboutDialog(self)

        # Menu setup
        self._init_menus()

    def _init_buttons(self):
        """Initialize buttons"""
        # Choose folder button
        self.choose_folder_button.installEventFilter(self)
        self.choose_folder_button.setIcon(
            MaterialIcons.icon(icon_name="folder_open", size=18, color="block")
        )
        self.choose_folder_button.setIconSize(MaterialIcons.SIZE_18)
        set_widget_text(widget=self.choose_folder_button, key="button.choose_folder")
        self.choose_folder_button.setProperty("class", "secondary")
        self.choose_folder_button.setCursor(Qt.CursorShape.PointingHandCursor)

        # Image OCR button
        self.image_ocr_button.setIcon(
            MaterialIcons.icon(icon_name="image_scanner", size=18, color="white")
        )
        self.image_ocr_button.setIconSize(MaterialIcons.SIZE_18)
        set_widget_text(widget=self.image_ocr_button, key="button.ocr_recognition")
        self.image_ocr_button.setProperty("class", "primary")
        self.image_ocr_button.clicked.connect(self.ocr_image_handler)

        # QR code OCR button
        self.qr_ocr_button.setIcon(
            MaterialIcons.icon(icon_name="qr_code_scanner", size=18)
        )
        self.qr_ocr_button.setIconSize(MaterialIcons.SIZE_18)
        set_widget_text(widget=self.qr_ocr_button, key="button.qr_recognition")
        self.qr_ocr_button.clicked.connect(self.ocr_qr_code_handler)

    def _init_tab_widget(self):
        """Initialize tab widget"""
        self.result_tab_widget.setTabsClosable(False)
        self.result_tab_widget.setTabIcon(
            0, MaterialIcons.icon(icon_name="ocr_result", size=18)
        )
        self.result_tab_widget.setTabIcon(
            1, MaterialIcons.icon(icon_name="sys_log", size=18)
        )
        set_widget_tab_text(
            widget=self.result_tab_widget,
            key="tab.recognition_result",
            tab_index=0,
            default="Recognition Result",
        )
        set_widget_tab_text(
            widget=self.result_tab_widget,
            key="tab.processing_log",
            tab_index=1,
            default="Processing Log",
        )
        self.qt_log_handler = QtLogSignalHandler(fmt=log_config.log_format)
        log_config.add_qt_handler(self.qt_log_handler)
        self.qt_log_handler.log_signal.connect(self.append_application_log)
        self.result_tab_widget.setCurrentIndex(0)

    def _init_menus(self):
        """Initialize menus"""
        self.settings_action_menu_item.triggered.connect(
            lambda: self.settings_dialog.view()
        )
        self.exit_action_menu_item.triggered.connect(self.close)
        self.prj_home_menu_item_action.triggered.connect(
            lambda: webbrowser.open("https://github.com/Byte-Biscuit/simple-smart-ocr")
        )
        self.about_menu_item_action.triggered.connect(lambda: self.about_dialog.exec())
        self.lang_chinese_action_menu_item.triggered.connect(
            lambda: self.set_language_handler(settings.LANGUAGE_ZH)
        )
        self.lang_english_action_menu_item.triggered.connect(
            lambda: self.set_language_handler(settings.LANGUAGE_EN)
        )

        self.language_action_group = QActionGroup(self)
        self.language_action_group.setExclusive(True)
        self.lang_chinese_action_menu_item.setActionGroup(self.language_action_group)
        self.lang_english_action_menu_item.setActionGroup(self.language_action_group)

        # Initialize language menu state based on settings
        default_language = settings.default_language
        if default_language == settings.LANGUAGE_ZH:
            self.lang_chinese_action_menu_item.setChecked(True)
            self.lang_english_action_menu_item.setChecked(False)
        elif default_language == settings.LANGUAGE_EN:
            self.lang_chinese_action_menu_item.setChecked(False)
            self.lang_english_action_menu_item.setChecked(True)

        # Menu i18n
        set_widget_text(widget=self.file_menu, key="menu.file")
        set_widget_text(widget=self.help_menu, key="menu.help")
        set_widget_text(widget=self.choose_language_menu_item, key="menu.language")
        set_widget_text(widget=self.settings_action_menu_item, key="menu.settings")
        set_widget_text(widget=self.exit_action_menu_item, key="menu.exit")
        set_widget_text(widget=self.prj_home_menu_item_action, key="menu.project_home")
        set_widget_text(widget=self.about_menu_item_action, key="about.title")

    def _init_managers(self):
        """Initialize managers"""
        self.file_tree_manager = FileTreeManager(self.tree_view, self)
        self.ocr_handler = OcrHandler(self)

    def _init_ocr_service(self):
        """Initialize OCR service"""
        self.ocr_service = OcrService()
        set_widget_status_message(
            widget=self.status_bar,
            key="status_bar.ready",
            default="Ready",
        )

    def _init_file_monitoring(self):
        """Initialize file monitoring"""
        self.file_watcher = FileWatcher()
        self.file_watcher.directory_changed.connect(self.on_directory_changed)

    def _init_target_path(self):
        """Initialize target path"""
        self.target_path = None
        self.current_image_path = None

        if settings.image_folder_path:
            self.target_path = Path(settings.image_folder_path)
            self.image_folder_view_label.setText(
                truncate_text_for_widget(
                    widget=self.image_folder_view_label, text=str(self.target_path)
                )
            )
            self.change_target_path_handler()

    def eventFilter(self, watched, event: QEvent):
        # 使用 shiboken6.isValid() 检查对象是否已被 C++ 销毁
        if not isValid(watched):
            return False
        event_type = event.type()
        # Main window
        if watched == self:
            if event_type == QEvent.Type.Resize:
                self.fresh_image_view_label_handler()
        # image_folder_view_label
        if watched == self.image_folder_view_label:
            if event_type == QEvent.Type.MouseButtonPress:
                self.choose_target_path_handler()
                return True
        # choose_folder_button
        if watched == self.choose_folder_button:
            if event_type == QEvent.Type.MouseButtonPress:
                self.choose_target_path_handler()
                return True
        # tree_view viewport
        if watched == self.tree_view.viewport():
            if event_type == QEvent.Type.MouseButtonPress:
                mouse_event = event if isinstance(event, QMouseEvent) else None
                if mouse_event and mouse_event.button() == Qt.MouseButton.LeftButton:
                    index = self.tree_view.indexAt(mouse_event.pos())
                    item = self.tree_view.model().itemFromIndex(index)
                    if item is None:
                        return True
                    data = item.data(Qt.UserRole + 1)
                    if isinstance(data, FileItem):
                        self.on_tree_item_clicked_handler(index)
                        return True
        # image_view_label
        if watched == self.image_view_label:
            if event_type == QEvent.Type.MouseButtonPress:
                mouse_event = event if isinstance(event, QMouseEvent) else None
                if mouse_event and mouse_event.button() == Qt.MouseButton.LeftButton:
                    self.show_full_image_handler(mouse_event)
        # main_splitter and view_splitter
        if watched == self.main_splitter or watched == self.view_splitter:
            if event_type == QEvent.Type.Resize:
                self.fresh_image_view_label_handler()
        return super().eventFilter(watched, event)

    def ocr_image_handler(self):
        """Handle OCR image recognition"""
        self.ocr_handler.start_ocr_image(self.ocr_service, self.current_image_path)

    def ocr_qr_code_handler(self):
        """Handle QR code recognition"""
        self.ocr_handler.start_qr_recognition(self.ocr_service, self.current_image_path)

    def fresh_image_view_label_handler(self):
        if self.current_image_path:
            pixmap = load_scaled_pixmap(
                image_path=self.current_image_path,
                target_size=self.image_view_label.size(),
            )
            if pixmap:
                self.image_view_label.setPixmap(pixmap)
            else:
                self.image_view_label.setText("Failed to load image")

    def status_bar_message_handler(self, msg: str, level: StatusMessageLevel = None):
        self.status_bar.showMessage(msg)
        if level == StatusMessageLevel.ERROR:
            self.status_bar.setProperty("class", "error")
        elif level == StatusMessageLevel.INFO:
            self.status_bar.setProperty("class", "info")
        elif level == StatusMessageLevel.WARNING:
            self.status_bar.setProperty("class", "warning")
        else:
            self.status_bar.setProperty("class", "")
        self.status_bar.style().unpolish(self.status_bar)
        self.status_bar.style().polish(self.status_bar)

    def change_target_path_handler(self):
        if not self.target_path or not self.target_path.exists():
            return
        if self.file_watcher.watching_path != self.target_path:
            if self.file_watcher.start_watching(self.target_path):
                log.info(f"Started watching directory: {self.target_path}")
            else:
                log.error(f"Failed to watch directory: {self.target_path}")
        item = self.file_tree_manager.get_target_items(self.target_path)
        self.file_tree_manager.construct_treeview(item=item)

    def on_directory_changed(self):
        log.info(f"Directory changed: {self.target_path}")
        if self.target_path and self.target_path.exists():
            item = self.file_tree_manager.get_target_items(self.target_path)
            self.file_tree_manager.construct_treeview(item=item)
        else:
            model = QStandardItemModel()
            self.tree_view.setModel(model)
            self.target_path = None
            self.image_folder_view_label.setText(
                s_tr(key="label.please_select_image_directory")
            )

    def choose_target_path_handler(self):
        file_path = QFileDialog.getExistingDirectory(
            self, s_tr("dialog.choose_directory")
        )
        if not file_path:
            return
        self.target_path = Path(file_path)
        settings.image_folder_path = str(self.target_path)
        self.image_folder_view_label.setText(
            truncate_text_for_widget(
                widget=self.image_folder_view_label, text=str(self.target_path)
            )
        )
        log.info(f"choose target path: {self.target_path}")
        self.change_target_path_handler()

    def on_tree_item_clicked_handler(self, index: QModelIndex):
        item = self.tree_view.model().itemFromIndex(index)
        data = item.data(Qt.UserRole + 1)
        if isinstance(data, FileItem):
            self.current_image_path = data.file_path
            self.fresh_image_view_label_handler()

    def show_full_image_handler(self, event: QMouseEvent):
        if self.current_image_path:
            log.info(f"Show full image: {self.current_image_path}")
            self.image_view_dialog.view_image(self.current_image_path)

    def set_language_handler(self, lang: str):
        if lang == settings.LANGUAGE_ZH:
            self.lang_chinese_action_menu_item.setChecked(True)
            self.lang_english_action_menu_item.setChecked(False)
        elif lang == settings.LANGUAGE_EN:
            self.lang_chinese_action_menu_item.setChecked(False)
            self.lang_english_action_menu_item.setChecked(True)
        set_language(lang)
        log.info(f"Set application language to: {lang}")

    def append_application_log(self, msg: str):
        self.ocr_sys_log_plain_text_edit.appendPlainText(msg)

    def closeEvent(self, event):
        # Cancel any running OCR operation
        self.ocr_handler.cancel_operations()
        self.file_watcher.stop_watching()
        super().closeEvent(event)

    def center_window(self, offset_y=-50):
        """Center the main window and optionally offset it upward

        Args:
            offset_y: Y-axis offset,negative values shift upward(in pixels)
        """
        screen = QApplication.primaryScreen().geometry()
        window_geometry = self.frameGeometry()

        # Calculate center position
        center_x = (screen.width() - window_geometry.width()) // 2
        center_y = (screen.height() - window_geometry.height()) // 2 + offset_y

        self.move(center_x, center_y)
