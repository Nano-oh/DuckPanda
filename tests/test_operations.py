"""Unit tests for extract_pandas_calls() and PANDAS_OPERATIONS."""

import pytest

from duckpanda.duckpanda import PANDAS_OPERATIONS, extract_pandas_calls


def test_finds_known_operations_in_order():
    code = "df = pd.read_csv('a.csv')\ndf = df.dropna()\n"
    assert extract_pandas_calls(code) == ["read_csv", "dropna"]


def test_each_operation_is_reported_once():
    code = "df = df.dropna()\ndf = df.dropna()\ndf = df.dropna()\n"
    assert extract_pandas_calls(code) == ["dropna"]


def test_custom_operation_list_filters_results():
    code = "df = pd.read_csv('a.csv')\ndf = df.dropna()\ndf = df.fillna(0)\n"
    assert extract_pandas_calls(code, operations=["fillna"]) == ["fillna"]


def test_ignores_unrelated_calls():
    assert extract_pandas_calls("print(len([1, 2, 3]))") == []


def test_empty_code_returns_empty_list():
    assert extract_pandas_calls("") == []


def test_invalid_python_raises_syntax_error():
    with pytest.raises(SyntaxError):
        extract_pandas_calls("df = = broken(")


@pytest.mark.parametrize("operation", ["read_csv", "dropna", "fillna", "drop_duplicates", "groupby"])
def test_core_operations_are_supported(operation):
    assert operation in PANDAS_OPERATIONS
