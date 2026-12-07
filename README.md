# DuckPanda 🐤
Initial Description (Jeo)
Scores student explanations of pandas data-cleaning code from 1 to 100 and flags missed operations. 
- an object-oriented data science library inspired by rubber duck debugging. Import .ipynb or .py files, explain your code, and get a duck Score evaluating how accurately your explanation matches your code's actual logic

[![Python](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

# UML Diagram
```mermaid
classDiagram
    class CodeArtifact {
        <<abstract>>
        # _filepath : str
        # _source_code : str
        + filepath : str
        + source_code : str
        # _read_raw_content() str
        + parse_operations()* list~str~
    }

    class ScriptArtifact {
        + parse_operations() list~str~
    }

    class NotebookArtifact {
        + parse_operations() list~str~
    }

    class DuckRubric {
        # _operation_keywords : dict
        # _max_score : int
        + max_score : int
        + score_explanation(operations, explanation) int
        + get_missing_operations(operations, explanation) list~str~
    }

    class DuckEvaluation {
        # _artifact : CodeArtifact
        # _rubric : DuckRubric
        # _explanation : str
        # _duck_score : int
        # _missing_ops : list~str~
        + duck_score : int
        + missing_ops : list~str~
        + summary() dict
        + __repr__() str
        + __str__() str
        + __eq__(other) bool
        + __lt__(other) bool
    }

    CodeArtifact <|-- ScriptArtifact
    CodeArtifact <|-- NotebookArtifact
    DuckEvaluation *-- CodeArtifact : uses
    DuckEvaluation *-- DuckRubric : uses
