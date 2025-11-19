# -*- coding: utf-8 -*-
"""
Translation Manager - Handles application internationalization
"""

import json
import locale
import weakref
from pathlib import Path
from typing import Dict, Optional
from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QWidget
from main.logger_config import log


class TranslationManager(QObject):
    language_changed = Signal(str)

    _instance = None

    WIDGET_TYPE_TEXT = "text"
    WIDGET_TYPE_TOOLTIP = "tooltip"
    WIDGET_TYPE_TITLE = "title"
    WIDGET_TYPE_TAB_TEXT = "tab_text"
    WIDGET_TYPE_STATUS_MESSAGE = "status_message"
    WIDGET_TYPE_TEXT_BROWSER_HTML = "text_browser_html"

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized"):
            return

        super().__init__()
        self._initialized = True

        # Basic translation functionality
        self._current_language = self._detect_system_language()
        self._translations: Dict[str, Dict[str, str]] = {}
        self._fallback_language = "en"

        # Smart widget caching functionality
        self._widget_translations: Dict[int, Dict] = {}
        self._weak_refs: Dict[int, weakref.ref] = {}

        # Timer for cleanup
        self._cleanup_timer = QTimer()
        self._cleanup_timer.timeout.connect(self._cleanup_dead_references)
        self._cleanup_timer.start(30000)  # Cleanup every 30 seconds

        # Initialize translations
        self._init_translations()

        # Connect language change signal to widget updates
        self.language_changed.connect(self._update_all_widgets)

    def _detect_system_language(self) -> str:
        """Detect system language"""
        try:
            # First check default language in settings
            try:
                from main.settings import settings

                if hasattr(settings, "default_language") and settings.default_language:
                    log.info(
                        f"Using language from settings: {settings.default_language}"
                    )
                    return settings.default_language
            except ImportError:
                pass

            # Detect system language
            system_locale = locale.getdefaultlocale()[0]
            if system_locale and system_locale.startswith("zh"):
                log.info("Detected Chinese system locale")
                return "zh"
            log.info("Using default English language")
            return "en"
        except Exception as e:
            log.warning(f"Failed to detect system language: {e}")
            return "en"

    def _init_translations(self):
        """Initialize translation data"""
        self._load_all_translations()

    def _get_translations_dir(self) -> Path:
        """Get translations file directory"""
        return Path(__file__).parent / "translations"

    def _load_all_translations(self):
        """Load all available translations"""
        translations_dir = self._get_translations_dir()

        if not translations_dir.exists():
            log.warning(f"Translations directory not found: {translations_dir}")
            return

        for file_path in translations_dir.glob("*.json"):
            lang_code = file_path.stem
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    self._translations[lang_code] = json.load(f)
                log.info(f"Loaded translation for language: {lang_code}")
            except Exception as e:
                log.error(f"Failed to load translation {file_path}: {e}")

    # ========== Basic translation functionality ==========

    def set_language(self, language_code: str):
        """Set current language"""
        if language_code == self._current_language:
            return

        if (
            language_code not in self._translations
            and language_code != self._fallback_language
        ):
            log.warning(
                f"Language {language_code} not available, falling back to {self._fallback_language}"
            )
            language_code = self._fallback_language

        self._current_language = language_code
        log.info(f"Language changed to: {language_code}")

        # Save to settings
        try:
            from main.settings import settings

            setattr(settings, "default_language", language_code)
            log.info(f"Saved language preference to settings: {language_code}")
        except ImportError:
            log.warning("Settings module not available, language preference not saved")

        # Emit signal (will automatically trigger widget updates)
        self.language_changed.emit(language_code)

    def get_current_language(self) -> str:
        """Get current language"""
        return self._current_language

    def translate(self, key: str, default: Optional[str] = None) -> str:
        """
        Translate text

        Args:
            key: Translation key
            default: Default text, returned if no translation is found

        Returns:
            Translated text
        """
        # Try current language
        if self._current_language in self._translations:
            if key in self._translations[self._current_language]:
                return self._translations[self._current_language][key]

        # Fallback to default language
        if (
            self._fallback_language in self._translations
            and key in self._translations[self._fallback_language]
        ):
            return self._translations[self._fallback_language][key]

        # Return default value or key itself
        return default if default is not None else key

    def get_available_languages(self) -> Dict[str, str]:
        """Get available language list"""
        languages = {}
        for lang_code in self._translations:
            # Try to get localized name of the language
            lang_name = self.translate(f"language.{lang_code}")
            if lang_name == f"language.{lang_code}":
                # If no translation, use default name
                lang_name = {"en": "English", "zh": "中文"}.get(
                    lang_code, lang_code.upper()
                )
            languages[lang_code] = lang_name
        return languages

    def reload_translations(self):
        """Reload translations"""
        self._translations.clear()
        self._load_all_translations()
        self.language_changed.emit(self._current_language)

    # ========== Smart Widget caching functionality ==========

    def register_widget_translation(
        self,
        widget: QWidget,
        key: str,
        widget_type: str = WIDGET_TYPE_TEXT,
        default: Optional[str] = None,
        format_args: Optional[Dict] = None,
    ):
        """
        Register widget translation information

        Args:
            widget: Widget to register
            key: Translation key
            widget_type: Widget attribute type ('text', 'tooltip', 'title')
            default: Default text
            format_args: Format arguments for string interpolation (e.g., {'version': '1.0.0'})
        """
        widget_id = id(widget)

        # Create weak reference
        def cleanup_callback(ref):
            self._cleanup_widget(widget_id)

        weak_ref = weakref.ref(widget, cleanup_callback)
        self._weak_refs[widget_id] = weak_ref

        # Store translation information
        if widget_id not in self._widget_translations:
            self._widget_translations[widget_id] = {}

        self._widget_translations[widget_id][widget_type] = {
            "key": key,
            "default": default,
            "format_args": format_args,
        }

        # Apply translation immediately
        self._apply_translation_to_widget(
            widget, key, widget_type, default, format_args
        )

    def _cleanup_widget(self, widget_id: int):
        """Cleanup cache for destroyed widgets"""
        self._widget_translations.pop(widget_id, None)
        self._weak_refs.pop(widget_id, None)

    def _cleanup_dead_references(self):
        """Periodically cleanup dead weak references"""
        dead_ids = []
        for widget_id, weak_ref in self._weak_refs.items():
            if weak_ref() is None:  # Widget has been destroyed
                dead_ids.append(widget_id)

        for widget_id in dead_ids:
            self._cleanup_widget(widget_id)

    def _apply_translation_to_widget(
        self,
        widget: QWidget,
        key: str,
        widget_type: str,
        default: Optional[str] = None,
        format_args: Optional[Dict] = None,
    ):
        """Apply translation to widget"""
        translated_text = self.translate(key, default)

        # Apply format arguments if provided
        if format_args:
            try:
                translated_text = translated_text.format(**format_args)
            except (KeyError, ValueError) as e:
                log.warning(
                    f"Failed to format translation '{key}' with args {format_args}: {e}"
                )

        try:
            if widget_type == TranslationManager.WIDGET_TYPE_TEXT:
                if hasattr(widget, "setText"):
                    widget.setText(translated_text)
                elif hasattr(widget, "setTitle"):
                    widget.setTitle(translated_text)
            elif widget_type == TranslationManager.WIDGET_TYPE_TOOLTIP:
                if hasattr(widget, "setToolTip"):
                    widget.setToolTip(translated_text)
            elif widget_type == TranslationManager.WIDGET_TYPE_TITLE:
                if hasattr(widget, "setWindowTitle"):
                    widget.setWindowTitle(translated_text)
                elif hasattr(widget, "setTitle"):
                    widget.setTitle(translated_text)
            elif widget_type == TranslationManager.WIDGET_TYPE_STATUS_MESSAGE:
                if hasattr(widget, "showMessage"):
                    widget.showMessage(translated_text)
            elif widget_type.startswith(TranslationManager.WIDGET_TYPE_TAB_TEXT):
                tab_index = int(widget_type.split(":")[-1]) if ":" in widget_type else 0
                if hasattr(widget, "setTabText"):
                    widget.setTabText(tab_index, translated_text)
            elif widget_type == TranslationManager.WIDGET_TYPE_TEXT_BROWSER_HTML:
                if hasattr(widget, "setHtml"):
                    widget.setHtml(translated_text)
        except RuntimeError:
            # Widget has been destroyed, ignore silently
            pass

    def _update_all_widgets(self):
        """Update all cached widgets"""
        dead_ids = []

        for widget_id, translations in self._widget_translations.items():
            weak_ref = self._weak_refs.get(widget_id)
            if weak_ref is None:
                dead_ids.append(widget_id)
                continue

            widget = weak_ref()
            if widget is None:
                dead_ids.append(widget_id)
                continue

            # Update all translation types
            for widget_type, trans_info in translations.items():
                self._apply_translation_to_widget(
                    widget,
                    trans_info["key"],
                    widget_type,
                    trans_info["default"],
                    trans_info.get("format_args"),
                )

        # Cleanup dead references
        for widget_id in dead_ids:
            self._cleanup_widget(widget_id)

    # ========== Status query functionality ==========

    def get_cached_widgets_count(self) -> int:
        """Get current cached widget count"""
        return len(self._widget_translations)

    def get_translations_status(self) -> Dict[str, int]:
        """Get translation status statistics"""
        return {
            "loaded_languages": len(self._translations),
            "cached_widgets": len(self._widget_translations),
            "current_language": self._current_language,
        }


# Global translation manager instance
translation_manager = TranslationManager()


# ========== Convenience functions ==========


def tr(
    key: str,
    default: Optional[str] = None,
    widget: Optional[QWidget] = None,
    widget_type: str = TranslationManager.WIDGET_TYPE_TEXT,
    format_args: Optional[Dict] = None,
) -> str:
    """
    Enhanced translation function

    Args:
        key: Translation key
        default: Default value
        widget: Optional widget, if provided will be automatically registered and updated
        widget_type: Widget attribute type
        format_args: Format arguments for string interpolation (e.g., {'version': '1.0.0'})

    Returns:
        Translated text
    """
    # Get translated text
    translated_text = translation_manager.translate(key, default)

    # Apply format arguments if provided
    if format_args:
        try:
            translated_text = translated_text.format(**format_args)
        except (KeyError, ValueError) as e:
            log.warning(
                f"Failed to format translation '{key}' with args {format_args}: {e}"
            )

    # If widget is provided, register it with the manager
    if widget is not None:
        translation_manager.register_widget_translation(
            widget, key, widget_type, default, format_args
        )

    return translated_text


def s_tr(
    key: str,
    default: Optional[str] = None,
):
    """
    Simplified translation function

    Args:
        key: Translation key
        default: Default value

    Returns:
        Translated text
    """
    return translation_manager.translate(key, default)


def set_language(language_code: str):
    """Convenience interface for setting language"""
    translation_manager.set_language(language_code)


def get_current_language() -> str:
    """Convenience interface for getting current language"""
    return translation_manager.get_current_language()


def get_available_languages() -> Dict[str, str]:
    """Convenience interface for getting available language list"""
    return translation_manager.get_available_languages()


# ========== Convenience widget setting functions ==========


def set_widget_text(
    widget: QWidget,
    key: str,
    default: Optional[str] = None,
    format_args: Optional[Dict] = None,
):
    """Set widget text and register translation"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=TranslationManager.WIDGET_TYPE_TEXT,
        format_args=format_args,
    )


def set_widget_tooltip(widget: QWidget, key: str, default: Optional[str] = None):
    """Set widget tooltip and register translation"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=TranslationManager.WIDGET_TYPE_TOOLTIP,
    )


def set_widget_title(widget: QWidget, key: str, default: Optional[str] = None):
    """Set widget title and register translation"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=TranslationManager.WIDGET_TYPE_TITLE,
    )


def set_widget_tab_text(
    widget: QWidget,
    key: str,
    tab_index: int,
    default: Optional[str] = None,
):
    """Set widget tab text and register translation"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=f"{TranslationManager.WIDGET_TYPE_TAB_TEXT}:{tab_index}",
    )


def set_widget_status_message(widget: QWidget, key: str, default: Optional[str] = None):
    """Set widget status message and register translation"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=TranslationManager.WIDGET_TYPE_STATUS_MESSAGE,
    )


def set_widget_html(widget: QWidget, key: str, default: Optional[str] = None):
    """Set widget HTML content and register translation (for QTextBrowser, QLabel with rich text)"""
    return tr(
        key=key,
        default=default,
        widget=widget,
        widget_type=TranslationManager.WIDGET_TYPE_TEXT_BROWSER_HTML,
    )
