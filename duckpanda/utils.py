"""Helper utilities for loading artifacts and extracting pandas calls."""

import ast
from pathlib import Path
from typing import Iterable

from .codeartifact import CodeArtifact
from .notebookartifact import NotebookArtifact
from .scriptartifact import ScriptArtifact

PANDAS_OPERATIONS: tuple[str, ...] = (
    "read_csv",
    "read_excel",
    "read_json",
    "dropna",
    "fillna",
    "drop_duplicates",
    "replace",
    "drop",
    "rename",
    "astype",
    "duplicated",
    "isna",
    "notna",
    "groupby",
    "merge",
    "sort_values",
    "reset_index",
)


def extract_pandas_calls(
    code: str,
    operations: Iterable[str] = PANDAS_OPERATIONS,
    filename: str = "<snippet>",
) -> list[str]:
    """Extract unique matching pandas call names from a Python code string."""
    allowed = set(operations)
    tree = ast.parse(code, filename=filename)
    found: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Attribute):
                name = node.func.attr
            elif isinstance(node.func, ast.Name):
                name = node.func.id
            else:
                continue

            if name in allowed and name not in found:
                found.append(name)

    return found


def load_artifact(filepath: str) -> CodeArtifact:
    """Create a ScriptArtifact or NotebookArtifact based on file extension."""
    path = Path(filepath)
    suffix = path.suffix.lower()

    if suffix == ".py":
        return ScriptArtifact(str(path))
    if suffix == ".ipynb":
        return NotebookArtifact(str(path))

    raise ValueError(f"Unsupported artifact file type '{suffix}' for file: {filepath}")