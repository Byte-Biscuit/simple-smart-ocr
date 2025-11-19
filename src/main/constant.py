# -*- coding: utf-8 -*-
from enum import Enum
from pathlib import Path
import sys


class StatusMessageLevel(Enum):
    """Status bar message level enum.
    This enum defines the levels of messages that can be displayed in the status bar.
    It is used to categorize messages into different types for better user feedback.
    The levels include:
        - INFO: General information messages.
        - WARNING: Messages indicating potential issues or important notices.
        - ERROR: Error messages indicating issues or failures.

    Args:
        Enum (_type_): _description_
    """

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


def get_version():
    """Get version from pyproject.toml or fallback to bundled version"""
    try:
        # Try to read from pyproject.toml (development mode)
        import tomllib  # Python 3.11+

        # Find pyproject.toml
        if getattr(sys, "frozen", False):
            # Running as PyInstaller bundle
            base_path = Path(sys._MEIPASS)
            version_file = base_path / "_version.txt"
            if version_file.exists():
                return version_file.read_text().strip()
        else:
            # Running in development
            project_root = Path(__file__).parent.parent.parent
            pyproject_path = project_root / "pyproject.toml"
            if pyproject_path.exists():
                with open(pyproject_path, "rb") as f:
                    data = tomllib.load(f)
                    return data.get("project", {}).get("version", "1.0.0")
    except Exception:
        pass

    # Fallback version
    return "1.0.0"


VERSION = get_version()
