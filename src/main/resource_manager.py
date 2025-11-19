# -*- coding: utf-8 -*-
import sys
import os
from pathlib import Path


class ResourceManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized"):
            return

        self._initialized = True
        self._base_path = self._get_base_path()
        self._app_dir = self._get_app_dir()
        self._cache_dir = self._init_cache_dir()
        (self._app_dir / "logs").mkdir(exist_ok=True)

    def _get_base_path(self):
        if hasattr(sys, "_MEIPASS"):
            _internal_path = Path(sys._MEIPASS)
            return _internal_path
        else:
            return Path(__file__).resolve().parent

    def _get_app_dir(self):
        if hasattr(sys, "_MEIPASS"):
            return Path(sys.executable).parent
        else:
            return Path(__file__).resolve().parent.parent.parent

    def _init_cache_dir(self):
        cache_dir = self._app_dir / "cache"
        cache_dir.mkdir(exist_ok=True)
        (cache_dir / "models").mkdir(exist_ok=True)
        (cache_dir / "temp").mkdir(exist_ok=True)
        return cache_dir

    def get_resource_path(self, *path_parts):
        if hasattr(sys, "_MEIPASS"):
            return self._base_path.joinpath("main", *path_parts)
        else:
            return self._base_path.joinpath(*path_parts)

    def get_ui_path(self):
        return self.get_resource_path("ui")

    def get_assets_path(self):
        return self.get_resource_path("assets")

    def get_qss_file(self, filename="qss_desigin_system.qss"):
        return self.get_ui_path() / filename

    def get_cache_dir(self):
        return self._cache_dir

    def get_models_cache_dir(self):
        return self._cache_dir / "models"

    def get_temp_dir(self):
        return self._cache_dir / "temp"

    def get_logs_dir(self):
        return self._app_dir / "logs"

    def get_app_dir(self):
        return self._app_dir

    def file_exists(self, path):
        return Path(path).exists()

    def get_icon_path(self, icon_name):
        ui_icon_path = self.get_ui_path() / "icons" / icon_name
        if self.file_exists(ui_icon_path):
            return ui_icon_path

        assets_icon_path = self.get_assets_path() / icon_name
        if self.file_exists(assets_icon_path):
            return assets_icon_path

        return ui_icon_path

    def get_image_path(self, image_name):
        ui_image_path = self.get_ui_path() / image_name
        if self.file_exists(ui_image_path):
            return ui_image_path

        assets_image_path = self.get_assets_path() / image_name
        if self.file_exists(assets_image_path):
            return assets_image_path

        return ui_image_path

    def create_temp_file(self, suffix="", prefix="temp_"):
        temp_dir = self.get_temp_dir()
        import tempfile

        fd, path = tempfile.mkstemp(suffix=suffix, prefix=prefix, dir=str(temp_dir))
        os.close(fd)
        return Path(path)

    def cleanup_temp_files(self, max_age_hours=24):
        import time

        temp_dir = self.get_temp_dir()
        current_time = time.time()
        max_age_seconds = max_age_hours * 3600

        for temp_file in temp_dir.glob("temp_*"):
            if temp_file.is_file():
                file_age = current_time - temp_file.stat().st_mtime
                if file_age > max_age_seconds:
                    try:
                        temp_file.unlink()
                    except:
                        pass

    def get_debug_info(self):
        return {
            "base_path": str(self._base_path),
            "app_dir": str(self._app_dir),
            "cache_dir": str(self._cache_dir),
            "ui_path": str(self.get_ui_path()),
            "assets_path": str(self.get_assets_path()),
            "is_packaged": hasattr(sys, "_MEIPASS"),
            "executable": sys.executable,
        }


resource_manager = ResourceManager()
