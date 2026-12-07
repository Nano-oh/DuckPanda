# DuckPanda 🐤
Initial Description 
Scores student explanations of pandas data-cleaning code from 1 to 100 and flags missed operations. 
- an object-oriented data science library inspired by rubber duck debugging. Import .ipynb or .py files, explain your code, and get a duck Score evaluating how accurately your explanation matches your code's actual logic

[![Python](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

# UML Diagram
```mermaid
classDiagram
    class CodeArtifact {
        <<abstract>>
        -_filepath: str
        -_source_code: str
        +filepath: str (property + setter)
        +source_code: str (read-only property)
        #_read_raw_content() str
        +parse_operations()* list~str~
    }

    class ScriptArtifact {
        +parse_operations() list~str~
    }

    class NotebookArtifact {
        +parse_operations() list~str~
        -_get_code_cells() str
    }

    class DuckRubric {
        <<dataclass>>
        +min_words_per_op: int = 4
        +OPERATION_KEYWORDS: dict
        +evaluate(artifact, explanation) DuckEvaluation
    }

    class DuckEvaluation {
        <<total_ordering>>
        -_artifact: CodeArtifact
        -_rubric: DuckRubric
        -_explanation: str
        -_duck_score: int
        -_missing_ops: list~str~
        +duck_score: int (read-only)
        +missing_ops: list~str~ (read-only)
        +summary() dict
        -_duck_tier() str
        +__repr__()
        +__str__()
        +__eq__()
        +__lt__()
    }

    class utils_and_operations {
        <<module>>
        +load_artifact(path) CodeArtifact
        +extract_pandas_calls(code, ops)
    }

    CodeArtifact <|-- ScriptArtifact
    CodeArtifact <|-- NotebookArtifact
    DuckEvaluation *-- CodeArtifact : uses
    DuckEvaluation *-- DuckRubric : uses
classDiagram
    class CodeArtifact {
        <<abstract>>
        -_filepath: str
        -_source_code: str
        +filepath: str (property + setter)
        +source_code: str (read-only property)
        #_read_raw_content() str
        +parse_operations()* list~str~
    }

    class ScriptArtifact {
        +parse_operations() list~str~
    }

    class NotebookArtifact {
        +parse_operations() list~str~
        -_get_code_cells() str
    }

    class DuckRubric {
        <<dataclass>>
        +min_words_per_op: int = 4
        +OPERATION_KEYWORDS: dict
        +evaluate(artifact, explanation) DuckEvaluation
    }

    class DuckEvaluation {
        <<total_ordering>>
        -_artifact: CodeArtifact
        -_rubric: DuckRubric
        -_explanation: str
        -_duck_score: int
        -_missing_ops: list~str~
        +duck_score: int (read-only)
        +missing_ops: list~str~ (read-only)
        +summary() dict
        -_duck_tier() str
        +__repr__()
        +__str__()
        +__eq__()
        +__lt__()
    }

    class utils_and_operations {
        <<module>>
        +load_artifact(path) CodeArtifact
        +extract_pandas_calls(code, ops)
    }

    CodeArtifact <|-- ScriptArtifact
    CodeArtifact <|-- NotebookArtifact

    DuckRubric ..> CodeArtifact : uses
    DuckRubric ..> DuckEvaluation : creates

    DuckEvaluation --> CodeArtifact : has-a
    DuckEvaluation --> DuckRubric : has-a
    
