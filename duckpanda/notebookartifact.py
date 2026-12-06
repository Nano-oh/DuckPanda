"""Artifact reader for Jupyter Notebook (.ipynb) files."""

import ast
import json
from .codeartifact import CodeArtifact


class NotebookArtifact(CodeArtifact):
    """Extracts pandas operations from the code cells of a Jupyter notebook."""

    PANDAS_OPERATIONS = [
        "read_csv",
        "dropna",
        "fillna",
        "drop_duplicates",
        "groupby",
        "merge",
    ]

    def parse_operations(self) -> list[str]:
        """Extract and return unique pandas operations from notebook code cells."""
        code = self._get_code_cells()
        try:
            tree = ast.parse(code, filename=self.filepath)
        except SyntaxError as error:
            raise ValueError("Invalid Python code in notebook.") from error
        return self._extract_operations(tree)

    def _get_code_cells(self) -> str:
        """Join source code from code cells while ignoring markdown cells."""
        try:
            notebook = json.loads(self.source_code)
        except json.JSONDecodeError as error:
            raise ValueError("Invalid notebook JSON file.") from error

        all_code: list[str] = []
        for cell in notebook.get("cells", []):
            if cell.get("cell_type") == "code":
                source = cell.get("source", [])
                if isinstance(source, list):
                    source = "".join(source)
                all_code.append(source)

        return "\n".join(all_code)

    def _extract_operations(self, tree: ast.AST) -> list[str]:
        """Walk a parsed notebook AST and collect recognized pandas calls."""
        detected_operations: list[str] = []

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Attribute):
                    operation = node.func.attr
                elif isinstance(node.func, ast.Name):
                    operation = node.func.id
                else:
                    continue

                if operation in self.PANDAS_OPERATIONS and operation not in detected_operations:
                    detected_operations.append(operation)

        return detected_operations