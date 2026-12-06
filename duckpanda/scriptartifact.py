"""Artifact reader for standalone Python (.py) scripts."""

from .codeartifact import CodeArtifact
from .operations import extract_pandas_calls


class ScriptArtifact(CodeArtifact):
    """Extracts pandas cleaning operations from a Python script file."""

    def parse_operations(self) -> list[str]:
        """Parse the script's AST and return unique matched pandas calls."""
        try:
            return extract_pandas_calls(self.source_code, filename=self.filepath)
        except SyntaxError as error:
            raise ValueError("Invalid Python code in script.") from error