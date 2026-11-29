from abc import ABC, abstractmethod
from pathlib import Path

class CodeArtifact(ABC):
    """Abstract base class representing a data science code file (.py) or notebook (.ipynb)."""
    
    def __init__(self, filepath: str) -> None:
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
        """Validate and set the file path."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Filepath must be a non-empty string.")
        self._filepath = value.strip()
        
    @property
    def source_code(self) -> str:
        """Read the file's contents from disk as UTF-8 encoded text."""
        path = Path(self._filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {self._filepath}")
        if not path.is_file():
            raise ValueError(f"Path is not a file: {self._filepath}")
        return path.read_text(encoding="utf-8")
    
    @abstractmethod
    def parse_operations(self) -> list[str]:
        """Extract pandas operations from the artifact (implemented by subclasses)."""