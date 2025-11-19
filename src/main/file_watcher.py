from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from watchdog.events import (
    EVENT_TYPE_CREATED,
    EVENT_TYPE_MODIFIED,
    EVENT_TYPE_MOVED,
    EVENT_TYPE_DELETED,
)
from PySide6.QtCore import QObject, Signal
from pathlib import Path
import time
from main.settings import settings
from main.logger_config import log


class FileWatcherHandler(FileSystemEventHandler):
    def __init__(self, watcher):
        super().__init__()
        self.watcher = watcher
        self.extensions = tuple([f".{ext}" for ext in settings.supported_image_formats])
        self.last_modified_time = {}
        self.debounce_seconds = 1.0

    def on_any_event(self, event):
        if event.event_type in [
            EVENT_TYPE_CREATED,
            EVENT_TYPE_MODIFIED,
            EVENT_TYPE_MOVED,
            EVENT_TYPE_DELETED,
        ]:
            current_time = time.time()

            # Get path
            path = event.src_path

            # Check debounce
            if path in self.last_modified_time:
                if current_time - self.last_modified_time[path] < self.debounce_seconds:
                    return  # Ignore events that are too frequent

            # Update last modified time
            self.last_modified_time[path] = current_time

            # Handle event
            if (
                not event.is_directory
                and path.lower().endswith(self.extensions)
                and event.event_type
                in [
                    EVENT_TYPE_CREATED,
                    EVENT_TYPE_MOVED,
                ]
            ):
                log.info(f"File created or moved: {path}")
                self.watcher.directory_changed.emit()
            elif event.is_directory and event.event_type in [
                EVENT_TYPE_CREATED,
                EVENT_TYPE_MODIFIED,
                EVENT_TYPE_DELETED,
            ]:
                log.info(f"Directory created, modified, or deleted: {path}")
                self.watcher.directory_changed.emit()


class FileWatcher(QObject):
    directory_changed = Signal()

    def __init__(self):
        super().__init__()
        self.observer = None
        self.handler = None
        self.watching_path = None

    def start_watching(self, path: Path):
        if self.observer:
            self.stop_watching()

        if not path.exists():
            return False

        self.watching_path = path
        self.observer = Observer()
        self.handler = FileWatcherHandler(self)
        self.observer.schedule(self.handler, str(path), recursive=True)
        self.observer.start()
        return True

    def stop_watching(self):
        if self.observer:
            self.observer.stop()
            self.observer.join()
            self.observer = None
            self.handler = None
            self.watching_path = None
