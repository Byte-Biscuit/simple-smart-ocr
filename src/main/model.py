# -*- coding: utf-8 -*-


from pydantic import BaseModel, Field
from datetime import datetime
from pathlib import Path
from typing import List, Optional


class DirItem(BaseModel):
    """
    Directory model
    Represents a directory with its name, path, creation time, and lists of files and subdirectories.
    """

    dir_name: str
    dir_path: Path
    creation_time: datetime = datetime.min
    files: List["FileItem"] = Field(default_factory=list)
    dirs: List["DirItem"] = Field(default_factory=list)

    class Config:
        json_encoders = {Path: str, datetime: lambda dt: dt.isoformat()}


class FileItem(BaseModel):
    """
    File model
    Represents a file with its name, path, size, and creation time.
    This model is used to store information about files in a directory.
    It includes the file name, file path, file size, and creation time.
    Attributes:
        file_name (str): The name of the file.
        file_path (Path): The path to the file.
        file_size (int): The size of the file in bytes.
        creation_time (datetime): The creation time of the file.
    """

    file_name: Optional[str] = None
    file_path: Optional[Path] = None
    file_size: int = 0
    creation_time: datetime = datetime.min

    class Config:
        json_encoders = {Path: str, datetime: lambda dt: dt.isoformat()}
