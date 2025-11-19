# -*- coding: utf-8 -*-
"""
File Tree Manager - Handles directory tree operations
"""

import os
import subprocess
from pathlib import Path
from datetime import datetime
from typing import List
from PySide6.QtWidgets import QMenu, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from main.model import FileItem, DirItem
from main.settings import settings
from main.material_icons import MaterialIcons
from main.i18n.translation_manager import s_tr


class FileTreeManager:
    """Manages file tree operations and context menus"""

    def __init__(self, tree_view, parent_window):
        self.tree_view = tree_view
        self.parent_window = parent_window

    def get_target_items(self, target_path: Path) -> DirItem:
        """Recursively build directory structure"""
        dir_item = DirItem(dir_name=target_path.name, dir_path=target_path)
        try:
            dir_item.creation_time = datetime.fromtimestamp(
                os.path.getctime(target_path)
            )
        except:
            dir_item.creation_time = datetime.min

        for item in target_path.iterdir():
            if item.is_dir():
                if dir_item.dirs is None:
                    dir_item.dirs = []
                dir_item.dirs.append(self.get_target_items(item))
            elif (
                item.is_file()
                and item.suffix[1:].lower() in settings.supported_image_formats
            ):
                file_item = FileItem()
                file_item.file_path = item
                file_item.file_name = item.name
                try:
                    file_item.file_size = item.stat().st_size
                    created_time = datetime.fromtimestamp(os.path.getctime(item))
                    file_item.creation_time = created_time
                except OSError:
                    file_item.file_size = 0
                    file_item.creation_time = datetime.min
                if dir_item.files is None:
                    dir_item.files = []
                dir_item.files.append(file_item)

        if dir_item.files and len(dir_item.files) != 0:
            dir_item.files.sort(key=lambda x: x.creation_time, reverse=True)
        return dir_item

    def construct_treeview(self, item: DirItem):
        """Build directory tree view"""
        model = QStandardItemModel()
        root_item = model.invisibleRootItem()

        for dir_item in item.dirs:
            self._construct_sub_treeview(root_item, dir_item)
        for file_item in item.files:
            root_item.appendRow(self._create_file_row(file_item))

        self.tree_view.expandAll()
        self.tree_view.setModel(model)
        self.tree_view.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.tree_view.customContextMenuRequested.connect(self.show_context_menu)
        self.tree_view.header().setHidden(True)

    def _create_file_row(self, file_item: FileItem) -> List[QStandardItem]:
        """Create a row for file item"""
        name_item = QStandardItem(file_item.file_name)
        name_item.setData(file_item, Qt.UserRole + 1)
        return [name_item]

    def _construct_sub_treeview(self, parent_item: QStandardItem, item: DirItem):
        """Recursively construct sub-tree view"""
        dir_row = [QStandardItem(item.dir_name)]
        dir_row[0].setData(item, Qt.UserRole + 1)
        parent_item.appendRow(dir_row)
        current_item = dir_row[0]

        for dir_item in item.dirs:
            self._construct_sub_treeview(current_item, dir_item)
        for file_item in item.files or []:
            current_item.appendRow(self._create_file_row(file_item))

    def show_context_menu(self, position):
        """Show context menu for tree items"""
        index = self.tree_view.indexAt(position)
        if not index.isValid():
            return

        item = self.tree_view.model().itemFromIndex(index)
        data = item.data(Qt.UserRole + 1)

        if isinstance(data, FileItem):
            menu = QMenu(parent=self.tree_view)
            open_action = menu.addAction(s_tr("menu.open_folder"))
            delete_action = menu.addAction(s_tr("menu.delete_file"))
            open_action.setIcon(MaterialIcons.icon(icon_name="folder_open", size=18))
            delete_action.setIcon(MaterialIcons.icon(icon_name="file_delete", size=18))
            action = menu.exec(self.tree_view.viewport().mapToGlobal(position))

            if action == open_action:
                self._open_file_folder(data.file_path)
            elif action == delete_action:
                self._delete_file(data.file_path, item)

    def _open_file_folder(self, file_path: Path):
        """Open file's parent folder"""
        folder = file_path.parent
        try:
            if os.name == "nt":
                os.startfile(folder)
            elif os.name == "posix":
                subprocess.run(["xdg-open", str(folder)])
        except Exception as e:
            QMessageBox.warning(
                self.parent_window,
                s_tr("dialog.open_failed"),
                s_tr("dialog.cannot_open_folder").format(error=e),
            )

    def _delete_file(self, file_path: Path, tree_item: QStandardItem):
        """Delete file after confirmation"""
        reply = QMessageBox.question(
            self.parent_window,
            s_tr("dialog.confirm_delete"),
            s_tr("dialog.delete_file_question").format(filename=file_path.name),
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                os.remove(file_path)
                parent = tree_item.parent()
                if parent:
                    parent.removeRow(tree_item.row())
                else:
                    self.tree_view.model().removeRow(tree_item.row())
            except Exception as e:
                QMessageBox.warning(
                    self.parent_window,
                    s_tr("dialog.delete_failed"),
                    s_tr("dialog.cannot_delete_file").format(error=e),
                )
