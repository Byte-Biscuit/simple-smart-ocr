import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from PySide6.QtGui import QFontDatabase, QFont
from PySide6.QtCore import Qt

work_dir = Path(__file__).resolve().parent


class IconWindow(QWidget):
    def __init__(self):
        super().__init__()
        font_path = (
            work_dir
            / ".."
            / "main"
            / "ui"
            / "fonts"
            / "MaterialSymbolsRounded_48pt-Light.ttf"
        )
        # 加载 Material Icons 字体
        font_id = QFontDatabase.addApplicationFont(font_path.as_posix())
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        icon_font = QFont(font_family)
        layout = QVBoxLayout()

        # 创建一个标签并设置图标
        icon_label = QLabel("Home")  # 这里可以替换为你想要的图标名称
        icon_label.setFont(icon_font)
        icon_label.setText("\uef44测试其他内容")  # 这里是 "Home" 图标的 Unicode
        icon_label.setAlignment(Qt.AlignCenter)

        layout.addWidget(icon_label)

        self.setLayout(layout)
        self.setWindowTitle("Material Icons Example")
        self.setGeometry(100, 100, 300, 200)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = IconWindow()
    window.show()
    sys.exit(app.exec())
