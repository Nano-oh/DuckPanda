"""Unit tests for load_artifact()."""

import pytest

from duckpanda.duckpanda import NotebookArtifact, ScriptArtifact, load_artifact


def test_py_file_loads_as_script(script_file):
    assert isinstance(load_artifact(str(script_file)), ScriptArtifact)


def test_ipynb_file_loads_as_notebook(notebook_file):
    assert isinstance(load_artifact(str(notebook_file)), NotebookArtifact)


def test_extension_check_ignores_case(tmp_path):
    path = tmp_path / "UPPER.PY"
    path.write_text("x = 1\n", encoding="utf-8")
    assert isinstance(load_artifact(str(path)), ScriptArtifact)


def test_unsupported_extension_raises_value_error(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("hello", encoding="utf-8")
    with pytest.raises(ValueError):
        load_artifact(str(path))


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_artifact(str(tmp_path / "missing.py"))
