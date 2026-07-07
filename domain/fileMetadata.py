from dataclasses import dataclass
from pathlib import Path
from datetime import datetime


@dataclass
class FileMetadata:
    path: Path
    size_bytes: int
    extension: str
    modified_at: datetime
