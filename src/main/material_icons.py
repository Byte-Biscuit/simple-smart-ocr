from pathlib import Path
from PySide6.QtGui import QIcon, QPixmap, QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtCore import QSize, QByteArray, Qt
import re


class MaterialIcons:
    _icon_cache = {}

    @classmethod
    def initialize(cls, assets_path: Path) -> None:
        cls.assets_path = assets_path
        cls.SIZE_24 = QSize(24, 24)
        cls.SIZE_20 = QSize(20, 20)
        cls.SIZE_18 = QSize(18, 18)
        cls.SIZE_16 = QSize(16, 16)

    @classmethod
    def icon(cls, icon_name: str, size: int = 24, color: str = None) -> QIcon:
        cache_key = (icon_name, size, color)
        if cache_key in cls._icon_cache:
            return cls._icon_cache[cache_key]

        icon_path = Path(cls.assets_path, f"{icon_name}.svg")
        if not icon_path.exists():
            return QIcon()

        svg_content = icon_path.read_text(encoding="utf-8")
        if color:
            svg_content = re.sub(r'fill="[^"]*"', f'fill="{color}"', svg_content)

        renderer = QSvgRenderer(QByteArray(svg_content.encode("utf-8")))
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()
        icon = QIcon(pixmap)
        cls._icon_cache[cache_key] = icon
        return icon
