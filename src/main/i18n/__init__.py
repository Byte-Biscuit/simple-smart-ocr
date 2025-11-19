# -*- coding: utf-8 -*-
"""
Internationalization module initialization
"""

from .translation_manager import (
    translation_manager,
    tr,
    set_language,
    get_current_language,
)

__all__ = [
    "translation_manager",
    "tr",
    "set_language",
    "get_current_language",
]
