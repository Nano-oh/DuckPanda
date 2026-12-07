# DuckPanda 🦆

**A rubber-duck explanation scorer for pandas data-cleaning code.**
DuckPanda reads a Python script or Jupyter notebook, checks a student's written explanation against the pandas operations in the code, scores it from **1 to 100**, and lists the operations the student **missed**.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-pytest-brightgreen)

## Why DuckPanda?

*Rubber duck debugging* is a programming technique: explain your code out loud, line by line, to a rubber duck, and you often discover what you don't understand. DuckPanda applies the same idea to learning data cleaning. Students can run `df.dropna()` without being able to say what it does, and DuckPanda makes that gap visible, then lets them revise their explanation and score it again.

## Features

| Feature | What it does |
|---|---|
| **Pandas Operation Extractor** | Loads a `.py` or `.ipynb` file and detects pandas operations such as `read_csv`, `dropna`, `fillna`, `drop_duplicates`, `groupby` and `merge`. |
| **1-100 Duck Scorer** | Rates the explanation by how many detected operations it covers and how detailed it is. |
| **Missing Operation Feedback** | Lists the operations the student never mentioned, so they can revise and re-score. |
| **Score Comparison** | Evaluations can be compared with `<`, `>` and `==`, so improvement between drafts is easy to see. |

## Installation

```bash
pip install duckpanda
```

To work on the project itself, clone the repository and install it in editable mode:

```bash
git clone https://github.com/YOUR-USERNAME/duckpanda.git
cd duckpanda
python -m pip install -e .
```

DuckPanda needs Python 3.9 or newer and has **no third-party dependencies**: it only reads and parses code, so pandas does not need to be installed.

## Quick start

```python
from duckpanda import load_artifact, DuckRubric

# 1. Load a script or notebook (the file type is detected automatically)
artifact = load_artifact("sampledata/sample_cleaning.py")
print(artifact.parse_operations())
# ['read_csv', 'dropna', 'fillna', 'drop_duplicates', 'rename', 'sort_values']

# 2. Score the student's explanation
explanation = (
    "The script loads the students file with read_csv, then dropna removes "
    "rows with missing values and fillna fills any remaining gaps."
)
result = DuckRubric().evaluate(artifact, explanation)

print(result)
# [🦆] sampledata/sample_cleaning.py - Score: 60/100 | missing ops: 3

# 3. See what was missed, then revise and re-score
print(result.missing_ops)
# ['drop_duplicates', 'rename', 'sort_values']
```

Compare two drafts to track improvement:

```python
first = DuckRubric().evaluate(artifact, "This script cleans the student data.")
second = DuckRubric().evaluate(artifact, explanation)

print(first < second)        # True
print(second.summary())      # dictionary with filepath, duck_score, duck_tier, missing_operations
```

## How scoring works

| Part | Points | How it is earned |
|---|---|---|
| **Coverage** | up to 75 | The share of detected operations the explanation mentions, by name or by a plain-English phrase (for example "missing values" and "fills" for `fillna`). |
| **Depth** | up to 25 | The word count of the explanation compared with 4 words per detected operation. |

The score is always between 1 and 100 and maps to a duck tier:

| Score | Tier |
|---|---|
| 90 - 100 | 🦆🦆🦆 |
| 70 - 89 | 🦆🦆 |
| 1 - 69 | 🦆 |

> **Limitation:** scoring is keyword-based. DuckPanda checks whether an operation is *mentioned*, not whether the explanation is *correct*. Smarter matching is a possible future improvement.

## Supported pandas operations

`read_csv` · `read_excel` · `read_json` · `dropna` · `fillna` · `drop_duplicates` · `replace` · `drop` · `rename` · `astype` · `duplicated` · `isna` · `notna` · `groupby` · `merge` · `sort_values` · `reset_index`

## Object-oriented design

| Concept | Where it appears |
|---|---|
| **Abstraction** | `CodeArtifact` is an abstract base class with an abstract `parse_operations()`. |
| **Inheritance** | `ScriptArtifact` and `NotebookArtifact` inherit from `CodeArtifact`. |
| **Polymorphism** | `parse_operations()` behaves differently for scripts and notebooks, yet is called the same way. |
| **Encapsulation** | Protected attributes (`_filepath`, `_duck_score`), a validated `filepath` setter, and read-only properties (`source_code`, `duck_score`, `missing_ops`). |
| **Composition** | `DuckEvaluation` *has a* `CodeArtifact` and *has a* `DuckRubric`. |
| **Operator overloading** | `DuckEvaluation` defines `__eq__`, `__lt__`, `__repr__` and `__str__`. |

### UML class diagram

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
        -str _filepath
        -str _source_code
        +str filepath
        +str source_code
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
        +int min_words_per_op
        +evaluate(artifact, explanation) DuckEvaluation
    }
    class DuckEvaluation {
        -CodeArtifact _artifact
        -DuckRubric _rubric
        -str _explanation
        -int _duck_score
        -list~str~ _missing_ops
        +int duck_score
        +list~str~ missing_ops
        +summary() dict
        -_duck_tier() str
        +__repr__() str
        +__str__() str
        +__eq__(other) bool
        +__lt__(other) bool
    }
    CodeArtifact <|-- ScriptArtifact
    CodeArtifact <|-- NotebookArtifact
    DuckEvaluation --> CodeArtifact : has-a
    DuckEvaluation --> DuckRubric : has-a
    DuckRubric ..> CodeArtifact : uses
    DuckRubric ..> DuckEvaluation : creates
```

## Project structure

```
duckpanda/
├── duckpanda/
│   ├── __init__.py
│   ├── codeartifact.py       # CodeArtifact (abstract base class)
│   ├── scriptartifact.py     # ScriptArtifact (.py files)
│   ├── notebookartifact.py   # NotebookArtifact (.ipynb files)
│   ├── rubric.py             # DuckRubric (scoring and feedback)
│   ├── evaluation.py         # DuckEvaluation (result and comparison)
│   ├── operations.py         # shared list of pandas operations and extractor
│   └── utils.py              # load_artifact() helper
├── demos/
│   ├── demo.py
│   └── demo.ipynb
├── sampledata/
│   └── SLR.ipynb             # sample student notebook
├── tests/                    # pytest unit and integration tests
├── pyproject.toml
├── setup.py
├── requirements.txt
├── LICENSE
└── README.md
```

## Demos

- `demos/demo.ipynb`: a step-by-step notebook using a real student notebook (`sampledata/SLR.ipynb`).
- `demos/demo.py`: the same walkthrough as a script. Run it with `python demos/demo.py`.

## Running the tests

```bash
python -m pip install pytest pytest-cov
python -m pytest -v
python -m pytest --cov=duckpanda --cov-report=term-missing
```

## Authors

- Danecou James Dablio
- Bhoy Jeorge Galario
- Johnreck R. Martinez
- Shann NJ2 S. Paulin
- Juliana Rose Mae A. Rondina

Created as an Object-Oriented Programming course project.

## License

Released under the [MIT License](LICENSE).
