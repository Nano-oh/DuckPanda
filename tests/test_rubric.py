"""Unit tests for DuckRubric scoring and missing-operation feedback."""

import pytest

from duckpanda.duckpanda import DuckEvaluation, DuckRubric, ScriptArtifact

FULL = ("read_csv loads the file, dropna removes rows with missing values, "
        "fillna fills the remaining gaps with zero")


@pytest.fixture
def rubric():
    return DuckRubric()


@pytest.fixture
def script(script_file):
    return ScriptArtifact(str(script_file))      # ops: read_csv, dropna, fillna


def test_evaluate_returns_a_duck_evaluation(rubric, script):
    assert isinstance(rubric.evaluate(script, FULL), DuckEvaluation)


def test_complete_explanation_gets_full_score(rubric, script):
    result = rubric.evaluate(script, FULL)
    assert result.duck_score == 100
    assert result.missing_ops == []


def test_empty_explanation_gets_lowest_score_and_all_ops_missing(rubric, script):
    result = rubric.evaluate(script, "")
    assert result.duck_score == 1
    assert set(result.missing_ops) == {"read_csv", "dropna", "fillna"}


def test_partial_explanation_lists_only_the_missed_operations(rubric, script):
    result = rubric.evaluate(script, "dropna removes rows")
    assert set(result.missing_ops) == {"read_csv", "fillna"}


def test_more_complete_explanation_scores_higher(rubric, script):
    partial = rubric.evaluate(script, "dropna removes rows")
    assert rubric.evaluate(script, FULL).duck_score > partial.duck_score


def test_matching_is_case_insensitive(rubric, write_script):
    script = ScriptArtifact(str(write_script("df = df.dropna()\n")))
    assert rubric.evaluate(script, "DROPNA removes rows").missing_ops == []


def test_no_false_credit_between_similar_operations(rubric, write_script):
    """Regression: 'dropna' must not count for drop_duplicates, 'values' must not count for sort_values."""
    code = "df = df.dropna()\ndf = df.drop_duplicates()\ndf = df.sort_values('a')\n"
    script = ScriptArtifact(str(write_script(code)))
    result = rubric.evaluate(script, "dropna removes rows with missing values")
    assert set(result.missing_ops) == {"drop_duplicates", "sort_values"}


@pytest.mark.parametrize("explanation", ["", "x", "dropna", FULL, "word " * 500])
def test_score_always_stays_between_1_and_100(rubric, script, explanation):
    assert 1 <= rubric.evaluate(script, explanation).duck_score <= 100


def test_code_without_pandas_operations(rubric, write_script):
    script = ScriptArtifact(str(write_script("x = 1\n")))
    long_result = rubric.evaluate(script, "this code only sets a variable to one")
    short_result = rubric.evaluate(script, "hi")
    assert long_result.duck_score == 100 and long_result.missing_ops == []
    assert short_result.duck_score == 20


def test_none_explanation_is_treated_as_empty(rubric, script):
    assert rubric.evaluate(script, None).duck_score == 1


def test_min_words_per_op_changes_the_depth_requirement(script):
    strict = DuckRubric(min_words_per_op=50).evaluate(script, FULL)
    relaxed = DuckRubric(min_words_per_op=1).evaluate(script, FULL)
    assert relaxed.duck_score > strict.duck_score
