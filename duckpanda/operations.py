"""Shared list of pandas operations and the AST-based call extractor."""

import ast
from typing import Iterable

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