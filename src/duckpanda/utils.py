"""Helper utilities for loading artifacts and extracting pandas calls."""

from pathlib import Path

from .codeartifact import CodeArtifact
from .notebookartifact import NotebookArtifact
from .operations import PANDAS_OPERATIONS, extract_pandas_calls
from .scriptartifact import ScriptArtifact

__all__ = ["PANDAS_OPERATIONS", "extract_pandas_calls", "load_artifact"]


def load_artifact(filepath: str) -> CodeArtifact:
    """Create a ScriptArtifact or NotebookArtifact based on file extension."""
    path = Path(filepath)
    suffix = path.suffix.lower()

    if suffix == ".py":
        return ScriptArtifact(str(path))
    if suffix == ".ipynb":
        return NotebookArtifact(str(path))

    raise ValueError(f"Unsupported artifact file type '{suffix}' for file: {filepath}")