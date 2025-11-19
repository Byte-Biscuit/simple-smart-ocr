# -*- coding: utf-8 -*-
import os
import pickle
from pathlib import Path
from threading import Lock
from main.logger_config import log
from main.constant import VERSION


class Settings:
    _instance = None
    _lock = Lock()

    version = VERSION

    @property
    def _config_file(self):
        """Get config file path, prioritize using resource manager's cache directory"""
        try:
            from main.resource_manager import resource_manager

            return resource_manager.get_cache_dir() / "settings.pkl"
        except ImportError:
            # Fallback to original logic
            return Path(__file__).parent / "settings.pkl"

    # proxy
    proxy_enable = False
    proxy_server = "http://127.0.0.1:7890"

    # Application config. If you need to add config, add here and set default value. Do not use _ prefix for config.
    # Monitored image folder path
    image_folder_path = None
    # Default UI language
    LANGUAGE_EN = "en"
    LANGUAGE_ZH = "zh"
    supported_languages = {LANGUAGE_EN: "English", LANGUAGE_ZH: "中文"}
    # Default language, can be changed in settings dialog
    # If you need to add a new language, add it to supported_languages and set default_language
    default_language = LANGUAGE_ZH
    # Supported image formats
    supported_image_formats = [
        "jpg",
        "jpeg",
        "png",
        "bmp",
        "tiff",
        "webp",
        "gif",
    ]
    # OCR timeout seconds
    ocr_timeout_seconds = 20
    # OCR engine constants
    OCR_ENGINE_GOOGLE_GEMINI = "google_gemini"
    OCR_ENGINE_BCE_BAIDU_API = "baidu"

    ocr_engines = {
        OCR_ENGINE_GOOGLE_GEMINI: "Google Gemini",
        OCR_ENGINE_BCE_BAIDU_API: "Baidu API",
    }
    default_ocr_engine = OCR_ENGINE_BCE_BAIDU_API

    # google llm
    google_api_key = "YOUR_GOOGLE_API_KEY_HERE"
    google_gemini_supported_llms = [
        "gemini-2.5-pro",
        "gemini-2.5-flash",
        "gemini-2.0-flash",
    ]
    google_llm_model = "gemini-2.0-flash"

    # baidu bce
    baidu_api_key = "YOUR_BAIDU_API_KEY_HERE"
    baidu_secret_key = "YOUR_BAIDU_SECRET_KEY_HERE"

    def __new__(cls, *args: object, **kwargs: object) -> "Settings":
        """
        Singleton pattern implementation
        """
        if not cls._instance:
            with cls._lock:
                if not cls._instance:
                    cls._instance = super().__new__(cls)
                    cls._instance._init_settings()
        return cls._instance

    def _init_settings(self):
        """
        Initialize config, load from cache file or use default values
        """
        config_file = self._config_file
        if config_file.exists():
            try:
                with open(config_file, "rb") as fp:
                    data = pickle.load(fp)
                    if "version" in data and data["version"] != self.version:
                        log.warning(
                            f"Settings version mismatch: {data['version']} != {self.version}. Using default settings."
                        )
                        return
                    masked_data = {
                        k: (
                            "****" if "key" in k.lower() or "secret" in k.lower() else v
                        )
                        for k, v in data.items()
                    }
                    log.info(f"Loaded settings from {config_file}: {masked_data}")
                    for key, value in data.items():
                        if key.startswith("_") or callable(value):
                            continue
                        setattr(type(self), key, value)
            except Exception as e:
                log.error(f"Failed to load settings: {e}", exc_info=True)
        # Sync proxy env on startup
        self._update_proxy_env()

    def save_settings(self):
        """
        Save config to file
        """
        data = {
            key: value
            for key, value in type(self).__dict__.items()
            if not key.startswith("_") and not callable(value)
        }
        config_file = self._config_file
        with open(config_file, "wb") as f:
            log.info(f"Saving settings to {config_file}")
            pickle.dump(data, f)
        self._update_proxy_env()

    def __getattr__(self, name: str):
        """
        Dynamic attribute getter
        """
        return self.__dict__.get(name, None)

    def __setattr__(self, name: str, value: object) -> None:
        """
        Dynamic attribute setter and save
        """
        if name in type(self).__dict__:
            log.info(f"Update class-level setting param: {name}")
            setattr(type(self), name, value)
            # Monitor enable_proxy and proxy_host changes
            if name in ("enable_proxy", "proxy_host"):
                self._update_proxy_env()
            self.save_settings()
        else:
            log.info(f"Update instance-level setting param: {name}")
            super().__setattr__(name, value)

    def _update_proxy_env(self):
        """
        Set or clear http_proxy/https_proxy env vars according to enable_proxy and proxy_host
        """
        proxy_enable = getattr(type(self), "proxy_enable", False)
        proxy_server = getattr(type(self), "proxy_server", None)
        if proxy_enable and proxy_server:
            os.environ["http_proxy"] = proxy_server
            os.environ["https_proxy"] = proxy_server
            log.info(f"Set http_proxy/https_proxy to {proxy_server}")
        else:
            os.environ.pop("http_proxy", None)
            os.environ.pop("https_proxy", None)
            log.info("Cleared http_proxy/https_proxy environment variables")


settings = Settings()

# Example usage
if __name__ == "__main__":
    # Access configuration items
    print(f"Image Folder Path: {settings.image_folder_path}")
    print(f"Language: {settings.default_language}")

    # Modify configuration items
    # setting.language = "zh"
    print(f"Updated Language: {settings.default_language}")

    # setting.image_folder_path = "./new_images"
    print(f"Updated Image Folder Path: {settings.image_folder_path}")
