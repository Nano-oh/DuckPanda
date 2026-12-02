"""The blueprint for any code file or notebook so all file readers follow the same basic
rules and load text safely."""

from abc import ABC, abstractmethod
from pathlib import Path


class CodeArtifact(ABC):
    """Abstract base class representing a data science script (.py) or notebook (.ipynb)."""

    def __init__(self, filepath: str) -> None:
        """Initialize the artifact with a file path and load its UTF-8 (Unicode Transformation Format – 8-bit)
            text content. """
        self._filepath = ""
        self._source_code = ""
        self.filepath = filepath
        self._source_code = self._read_raw_content()

    @property
    def filepath(self) -> str:
        """Return the file path associated with the artifact."""
        return self._filepath

    @filepath.setter
    def filepath(self, value: str) -> None:
        """Validate and assign the target file path."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Filepath must be a non-empty string.")
        self._filepath = value.strip()

    @property
    def source_code(self) -> str:
        """Return the cached UTF-8 source text of the artifact."""
        return self._source_code

    def _read_raw_content(self) -> str:
        """Read and return the file contents from disk using UTF-8 encoding."""
        path = Path(self._filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {self._filepath}")
        if not path.is_file():
            raise ValueError(f"Path is not a file: {self._filepath}")
        return path.read_text(encoding="utf-8")

    @abstractmethod
    def parse_operations(self) -> list[str]:
        """Extract pandas operations from the artifact."""