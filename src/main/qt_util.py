from PySide6.QtWidgets import QApplication, QDialog
from PySide6.QtGui import QPixmap, QImageReader
from PySide6.QtCore import QDir, QSize, Qt
from pathlib import Path
from main.logger_config import log
from PySide6.QtGui import QFontMetrics, QFont


def strip_string(value) -> str:
    """
    Strips whitespace from a string value. If the input is None, returns an empty string.
    If the input is not a string, converts it to a string first.

    Args:
        value: The value to be processed. Can be None, string, or any other type.

    Returns:
        str: The stripped string with leading and trailing whitespace removed.
             Returns empty string if input is None.
    """
    if value is None:
        return ""

    return str(value).strip()


def truncate_text_for_widget(widget, text: str) -> str:
    """
    Truncates text to fit within a widget's width, adding ellipsis if necessary.

    Args:
        widget: The Qt widget to fit the text into. If None, uses default width of 50.
        text (str): The original text to be truncated.

    Returns:
        str: The truncated text with ellipsis if needed, or the original text if it fits.
    """
    if not text:
        return text

    if widget is None:
        widget_width = 50
        # Create a default font metrics if widget is None
        font_metrics = QFontMetrics(QFont())
    else:
        widget_width = widget.width()
        font_metrics = widget.fontMetrics()

    text_width = font_metrics.horizontalAdvance(text)

    if text_width <= widget_width:
        return text

    ellipsis = "..."
    ellipsis_width = font_metrics.horizontalAdvance(ellipsis)
    available_width = widget_width - ellipsis_width

    # Find the maximum text that fits
    for i in range(len(text), 0, -1):
        truncated = text[:i]
        if font_metrics.horizontalAdvance(truncated) <= available_width:
            return truncated + ellipsis

    return ellipsis


def get_screen_size():
    """Gets the screen size of the primary display.

    This function retrieves the width and height of the primary screen. If a QApplication instance
    does not already exist, it creates one to access the screen information.

    Returns:
        tuple: A tuple containing the width and height of the primary screen as integers.
               If the screen is not available, returns (None, None).
    """
    app = QApplication.instance()
    if app is None:
        app = QApplication([])  # Create a QApplication if not already created
    screen = app.primaryScreen()
    if screen is not None:
        size = screen.size()
        return size.width(), size.height()
    return None, None


def center_dialog_on_screen(dialog: QDialog, width: int = None, height: int = None):
    """
    Centers a given dialog on the screen and optionally sets its width and height.

    Args:
        dialog (QDialog): The dialog to be centered on the screen.
        width (int, optional): The desired width of the dialog. If None, the current width is used.
        height (int, optional): The desired height of the dialog. If None, the current height is used.
    """
    if dialog is None:
        return

    # Ensure the dialog is visible to calculate its size correctly
    if not dialog.isVisible():
        dialog.show()
        QApplication.processEvents()

    # Get screen size
    screen_width, screen_height = get_screen_size()
    if screen_width is None or screen_height is None:
        return

    # Set dialog width and height if specified
    if width is not None and height is not None:
        dialog.resize(width, height)
    else:
        # Current screen size percent 80%
        dialog.resize(int(screen_width * 0.8), int(screen_height * 0.8))

    # Get the actual width and height of the dialog
    widget_width = dialog.width()
    widget_height = dialog.height()

    # Calculate the center position
    x = (screen_width - widget_width) // 2
    y = (screen_height - widget_height * 1.08) // 2

    # Move the dialog to the center
    dialog.move(x, y)


def load_stylesheet(app: QApplication, qss_file: Path):
    """Loads a QSS stylesheet and applies it to the given QApplication instance.

    This function reads the QSS file, sets the current working directory to the QSS file's directory,
    and replaces any relative URLs in the stylesheet with absolute paths.

    Args:
        app (QApplication): The QApplication instance to which the stylesheet will be applied.
        qss_file (Path): The path to the QSS file to be loaded.
    """
    with open(qss_file, "r", encoding="utf-8") as fp:
        QDir.setCurrent(qss_file.parent.as_posix())
        style_sheet = fp.read()
        style_sheet = style_sheet.replace(
            "url(icons/", f"url({qss_file.parent.as_posix()}/icons/"
        )
        app.setStyleSheet(style_sheet)


def get_device_pixel_radio():
    """Gets the device pixel ratio of the primary screen.

    This function retrieves the device pixel ratio of the primary screen. If a QApplication instance
    does not already exist, it creates one to access the screen information.

    Returns:
        float: The device pixel ratio of the primary screen. If the screen is not available, returns 1.0.
    """
    screen = QApplication.primaryScreen()
    if screen is not None:
        return screen.devicePixelRatio()
    return 1.0


def load_scaled_pixmap(
    image_path: Path,
    target_size: QSize,
    scale_factor: float = 0.8,
    device_pixel_ratio: float = get_device_pixel_radio(),
) -> QPixmap:
    """
    Loads and scales an image with high-quality settings, preserving the aspect ratio.

    This function reads an image from the specified path, applies scaling based on the target size,
    scale factor, and device pixel ratio, and returns the resulting QPixmap. It ensures high-quality
    scaling and applies EXIF orientation if available.

    Args:
        image_path (Path): The path to the image file to be loaded.
        target_size (QSize): The desired target size for scaling the image.
        scale_factor (float, optional): A scaling factor to adjust the image size. Defaults to 0.8.
        device_pixel_ratio (float, optional): The device pixel ratio for high DPI displays. Defaults to the primary screen's ratio.

    Returns:
        QPixmap: The scaled image as a QPixmap object. If loading fails, returns None.
    """
    if not image_path or not image_path.exists():
        log.error(f"Invalid image path: {image_path}")
        return None

    # Calculate scaled size considering device pixel ratio
    scaled_width = int(target_size.width() * scale_factor * device_pixel_ratio)
    scaled_height = int(target_size.height() * scale_factor * device_pixel_ratio)

    # Configure image reader with high quality settings
    reader = QImageReader(str(image_path))
    reader.setAutoTransform(True)  # Apply EXIF orientation
    reader.setQuality(100)  # Set highest quality
    original_size = reader.size()

    # Calculate scaling while preserving aspect ratio
    if original_size.width() > scaled_width or original_size.height() > scaled_height:
        target_size = QSize(scaled_width, scaled_height)
        aspect_ratio = original_size.width() / original_size.height()
        if scaled_width / scaled_height > aspect_ratio:
            target_size.setWidth(int(scaled_height * aspect_ratio))
        else:
            target_size.setHeight(int(scaled_width / aspect_ratio))
        reader.setScaledSize(target_size)
    else:
        reader.setScaledSize(original_size)

    # Read the image
    image = reader.read()
    if image.isNull():
        log.error(f"Failed to load image: {image_path}")
        return None

    # Convert to pixmap with high quality settings
    pixmap = QPixmap.fromImage(image)

    # Scale the pixmap if needed with high quality
    if pixmap.width() > scaled_width or pixmap.height() > scaled_height:
        pixmap = pixmap.scaled(
            scaled_width,
            scaled_height,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )

    return pixmap
