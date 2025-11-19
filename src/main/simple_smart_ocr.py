# -*- coding: utf-8 -*-
import sys
from PySide6.QtWidgets import QApplication
from main.main_window import MainWindow
from main.qt_util import load_stylesheet
from main.material_icons import MaterialIcons
from main.resource_manager import resource_manager
from main.logger_config import log
from main.settings import settings


if __name__ == "__main__":
    # Fix Windows taskbar icon grouping
    try:
        from ctypes import windll

        myappid = f"bytebiscuit.simplesmartocr.app.{settings.version}"
        windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass

    application = QApplication(sys.argv)

    ui_path = resource_manager.get_ui_path()
    assets_path = resource_manager.get_assets_path()
    qss_file = resource_manager.get_qss_file()

    resource_manager.cleanup_temp_files()

    if resource_manager.file_exists(assets_path):
        MaterialIcons.initialize(assets_path=assets_path)
    else:
        log.warning(f"Warning: Assets path not found: {assets_path}")

    window = MainWindow()
    window.show()
    window.center_window(offset_y=-80)

    if resource_manager.file_exists(qss_file):
        load_stylesheet(application, qss_file)
    else:
        print(f"Warning: Could not load stylesheet from {qss_file}")

    sys.exit(application.exec())
