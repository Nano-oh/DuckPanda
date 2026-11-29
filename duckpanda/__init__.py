"""DuckPanda: Rubber-duck explanation scorere (1-100) for pandas code."""

from .codeartifact import CodeArtifact
from .evaluation import DuckEvaluation
from .notebookartifact import NotebookArtifact
from .rubric import DuckRubric
from .scriptartifact import ScriptArtifact
from .utils import PANDAS_OPERATIONS, extract_pandas_calls, load_artifact

__version__ = "0.1.0"

__all__ = [
    "CodeArtifact",
    "ScriptArtifact",
    "NotebookArtifact",
    "DuckRubric",
    "DuckEvaluation",
    "load_artifact",
    "extract_pandas_calls",
    "PANDAS_OPERATIONS"
]
