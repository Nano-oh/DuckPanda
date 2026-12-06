"""Artifact reader for Jupyter Notebook (.ipynb) files."""

import json

from .codeartifact import CodeArtifact
from .operations import extract_pandas_calls


class NotebookArtifact(CodeArtifact):
    """Extracts pandas operations from the code cells of a Jupyter notebook."""

    def parse_operations(self) -> list[str]:
        """Extract and return unique pandas operations from notebook code cells."""
        code = self._get_code_cells()
        try:
            return extract_pandas_calls(code, filename=self.filepath)
        except SyntaxError as error:
            raise ValueError("Invalid Python code in notebook.") from error

    def _get_code_cells(self) -> str:
        """Join source from code cells, ignoring Markdown cells and IPython magics."""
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
                # Skip %magic and !shell lines, which are not valid Python.
                lines = [
                    line for line in source.splitlines()
                    if not line.lstrip().startswith(("%", "!"))
                ]
                all_code.append("\n".join(lines))

        return "\n".join(all_code)