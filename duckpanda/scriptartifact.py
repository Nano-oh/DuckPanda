"""Artifact reader for standalone Python (.py) scriipts."""

import ast
from .codeartifact import CodeArtifact


class ScriptArtifact(CodeArtifact):
    """Extracts pandas cleaning operations from a Python script file."""
    
    OPERATIONS = {
        "dropna", "fillna", "drop_duplicates", "replace",
        "drop", "rename", "astype", "duplicated",
        "isna", "notna", "sort_values", "reset_index",
    }

    def parse_operations(self) -> list[str]:
        """Parse the script's AST and return unique matched pandas method calls."""
        tree = ast.parse(self.source_code, filename=self.filepath)
        found: list[str] = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                name = node.func.attr
                if name in self.OPERATIONS and name not in found:
                    found.append(name)

        return found