# -*- coding: utf-8 -*-
# Commented out IPython magic to ensure Python compatibility.
# %%writefile codeartifact.py
# 
# from abc import ABC, abstractmethod
# import os
# 
# class CodeArtifact(ABC):
# 
#     def __init__(self, filepath):
#         self.filepath = filepath
#         self._source_code = self._read_raw_content()
# 
#     @property
#     def filepath(self):
#         return self._filepath
# 
#     @filepath.setter
#     def filepath(self, value):
#         if not isinstance(value, str) or not value.strip():
#             raise ValueError("Filepath cannot be empty.")
# 
#         self._filepath = value
# 
#     @property
#     def source_code(self):
#         return self._source_code
# 
#     def _read_raw_content(self):
#         if not os.path.exists(self._filepath):
#             raise FileNotFoundError(self._filepath)
# 
#         with open(self._filepath, "r", encoding="utf-8") as file:
#             return file.read()
# 
#     @abstractmethod
#     def parse_operations(self):
#         pass

# Commented out IPython magic to ensure Python compatibility.
# %%writefile notebookartifact.py
# 
# import json
# import ast
# from codeartifact import CodeArtifact
# 
# 
# class NotebookArtifact(CodeArtifact):
#     """
#     Child class for reading Jupyter Notebook files
#     and detecting pandas operations.
#     """
# 
#     PANDAS_OPERATIONS = [
#         "read_csv",
#         "dropna",
#         "fillna",
#         "drop_duplicates",
#         "groupby",
#         "merge"
#     ]
# 
#     def parse_operations(self) -> list[str]:
#         """
#         Extract pandas operations from notebook code cells.
#         """
# 
#         code = self._get_code_cells()
# 
#         try:
#             tree = ast.parse(code)
#         except SyntaxError as error:
#             raise ValueError(
#                 "Invalid Python code in notebook."
#             ) from error
# 
#         return self._extract_operations(tree)
# 
#     def _get_code_cells(self) -> str:
#         """
#         Extract only Python code cells.
#         Markdown cells are ignored.
#         """
# 
#         try:
#             notebook = json.loads(self.source_code)
#         except json.JSONDecodeError as error:
#             raise ValueError(
#                 "Invalid notebook JSON file."
#             ) from error
# 
#         all_code = []
# 
#         for cell in notebook.get("cells", []):
# 
#             if cell.get("cell_type") == "code":
# 
#                 source = cell.get("source", [])
# 
#                 if isinstance(source, list):
#                     source = "".join(source)
# 
#                 all_code.append(source)
# 
#         return "\n".join(all_code)
# 
#     def _extract_operations(self, tree: ast.AST) -> list[str]:
#         """
#         Detect supported pandas operation names.
#         """
# 
#         detected_operations = []
# 
#         for node in ast.walk(tree):
# 
#             if isinstance(node, ast.Call):
# 
#                 if isinstance(node.func, ast.Attribute):
#                     operation = node.func.attr
# 
#                 elif isinstance(node.func, ast.Name):
#                     operation = node.func.id
# 
#                 else:
#                     continue
# 
#                 if (operation in self.PANDAS_OPERATIONS
#                         and operation not in detected_operations):
# 
#                     detected_operations.append(operation)
# 
#         return detected_operations

import json

sample_notebook = {
    "cells": [
        {
            "cell_type": "code",
            "source": [
                "import pandas as pd\n",
                "df = pd.read_csv('students.csv')\n"
            ]
        },
        {
            "cell_type": "markdown",
            "source": [
                "This section explains the dataset."
            ]
        },
        {
            "cell_type": "code",
            "source": [
                "df = df.dropna()\n",
                "df = df.fillna(0)\n",
                "df = df.drop_duplicates()\n",
                "df = df.groupby('Course').mean()\n"
            ]
        }
    ]
}

with open("sample.ipynb", "w", encoding="utf-8") as file:
    json.dump(sample_notebook, file)

print("Sample notebook made!")

from duckpanda.notebookartifact import NotebookArtifact

notebook = NotebookArtifact("sample.ipynb")
operations = notebook.parse_operations()

print("File:", notebook.filepath)
print("Detected Operations:", operations)
print("Total Operations:", len(operations))
