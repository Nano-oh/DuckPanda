"""Unit tests for CodeArtifact, ScriptArtifact and NotebookArtifact."""

import json

import pytest

from conftest import make_notebook
from duckpanda import CodeArtifact, NotebookArtifact, ScriptArtifact


# ---------- CodeArtifact (abstract base) ----------

def test_code_artifact_cannot_be_instantiated(script_file):
    with pytest.raises(TypeError):
        CodeArtifact(str(script_file))


# ---------- encapsulation (shared by both children) ----------

def test_filepath_is_stripped(script_file):
    artifact = ScriptArtifact(f"  {script_file}  ")
    assert artifact.filepath == str(script_file)


@pytest.mark.parametrize("bad_path", ["", "   ", None, 123])
def test_filepath_rejects_empty_or_non_string(bad_path):
    with pytest.raises(ValueError):
        ScriptArtifact(bad_path)


def test_missing_file_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        ScriptArtifact(str(tmp_path / "nope.py"))


def test_directory_path_raises_value_error(tmp_path):
    with pytest.raises(ValueError):
        ScriptArtifact(str(tmp_path))


def test_source_code_is_loaded_and_read_only(script_file):
    artifact = ScriptArtifact(str(script_file))
    assert "read_csv" in artifact.source_code
    with pytest.raises(AttributeError):
        artifact.source_code = "changed"


def test_filepath_setter_validates_after_creation(script_file):
    artifact = ScriptArtifact(str(script_file))
    with pytest.raises(ValueError):
        artifact.filepath = "   "


# ---------- ScriptArtifact ----------

def test_script_detects_operations(script_file):
    assert ScriptArtifact(str(script_file)).parse_operations() == ["read_csv", "dropna", "fillna"]


def test_script_with_invalid_syntax_raises_value_error(write_script):
    path = write_script("df = = broken(")
    with pytest.raises(ValueError):
        ScriptArtifact(str(path)).parse_operations()


# ---------- NotebookArtifact ----------

def test_notebook_joins_code_cells_and_ignores_markdown(notebook_file):
    # drop_duplicates only appears in a markdown cell, so it must NOT be detected
    ops = NotebookArtifact(str(notebook_file)).parse_operations()
    assert ops == ["read_csv", "dropna"]


def test_notebook_accepts_source_as_plain_string(tmp_path):
    nb = make_notebook([("code", "df = df.fillna(0)\n")])
    path = tmp_path / "string_source.ipynb"
    path.write_text(json.dumps(nb), encoding="utf-8")
    assert NotebookArtifact(str(path)).parse_operations() == ["fillna"]


def test_notebook_skips_magic_and_shell_lines(tmp_path):
    nb = make_notebook([("code", ["%matplotlib inline\n", "!pip install pandas\n", "df = df.dropna()\n"])])
    path = tmp_path / "magics.ipynb"
    path.write_text(json.dumps(nb), encoding="utf-8")
    assert NotebookArtifact(str(path)).parse_operations() == ["dropna"]


def test_notebook_with_invalid_json_raises_value_error(tmp_path):
    path = tmp_path / "broken.ipynb"
    path.write_text("{invalid json}", encoding="utf-8")
    with pytest.raises(ValueError):
        NotebookArtifact(str(path)).parse_operations()


def test_notebook_without_code_cells_returns_empty_list(tmp_path):
    nb = make_notebook([("markdown", ["# just notes"])])
    path = tmp_path / "notes.ipynb"
    path.write_text(json.dumps(nb), encoding="utf-8")
    assert NotebookArtifact(str(path)).parse_operations() == []


# ---------- polymorphism ----------

def test_children_share_the_same_interface(script_file, notebook_file):
    for artifact in (ScriptArtifact(str(script_file)), NotebookArtifact(str(notebook_file))):
        assert isinstance(artifact, CodeArtifact)
        assert isinstance(artifact.parse_operations(), list)
