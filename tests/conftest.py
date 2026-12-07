"""Shared fixtures for the DuckPanda test suite."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))   # lets the tests run even without `pip install -e .`

SCRIPT_CODE = (
    "import pandas as pd\n"
    "df = pd.read_csv('students.csv')\n"
    "df = df.dropna()\n"
    "df = df.fillna(0)\n"
)


def make_notebook(cells):
    """Build a minimal notebook dict from (cell_type, source) pairs."""
    return {
        "cells": [{"cell_type": t, "metadata": {}, "source": s} for t, s in cells],
        "metadata": {}, "nbformat": 4, "nbformat_minor": 5,
    }


@pytest.fixture
def script_file(tmp_path):
    """A small cleaning script: read_csv, dropna, fillna."""
    path = tmp_path / "clean.py"
    path.write_text(SCRIPT_CODE, encoding="utf-8")
    return path


@pytest.fixture
def notebook_file(tmp_path):
    """A notebook with a markdown cell and two code cells."""
    nb = make_notebook([
        ("markdown", ["Remember to call df.drop_duplicates() later"]),
        ("code", ["import pandas as pd\n", "df = pd.read_csv('a.csv')\n"]),
        ("code", ["df = df.dropna()\n"]),
    ])
    path = tmp_path / "clean.ipynb"
    path.write_text(json.dumps(nb), encoding="utf-8")
    return path


@pytest.fixture
def write_script(tmp_path):
    """Factory: write any code string to a .py file and return its path."""
    def _write(code, name="custom.py"):
        path = tmp_path / name
        path.write_text(code, encoding="utf-8")
        return path
    return _write
