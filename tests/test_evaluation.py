"""Unit tests for DuckEvaluation: properties, summary, text output and comparisons."""

import pytest

from duckpanda.duckpanda import DuckEvaluation, DuckRubric, ScriptArtifact


@pytest.fixture
def make_eval(script_file):
    artifact = ScriptArtifact(str(script_file))

    def _make(score, missing=None):
        return DuckEvaluation(artifact, DuckRubric(), "some explanation", score, missing)
    return _make


def test_duck_score_is_read_only(make_eval):
    with pytest.raises(AttributeError):
        make_eval(50).duck_score = 99


def test_missing_ops_returns_a_copy(make_eval):
    evaluation = make_eval(50, ["dropna"])
    evaluation.missing_ops.append("fillna")
    assert evaluation.missing_ops == ["dropna"]


def test_missing_ops_defaults_to_empty_list(make_eval):
    assert make_eval(50).missing_ops == []


@pytest.mark.parametrize("score, tier", [(100, "🦆🦆🦆"), (90, "🦆🦆🦆"), (89, "🦆🦆"),
                                         (70, "🦆🦆"), (69, "🦆"), (1, "🦆")])
def test_duck_tier_boundaries(make_eval, score, tier):
    assert make_eval(score).summary()["duck_tier"] == tier


def test_summary_contains_all_fields(make_eval, script_file):
    summary = make_eval(80, ["fillna"]).summary()
    assert summary == {
        "filepath": str(script_file),
        "duck_score": 80,
        "duck_tier": "🦆🦆",
        "missing_operations": ["fillna"],
    }


def test_repr_and_str(make_eval, script_file):
    evaluation = make_eval(80, ["fillna"])
    assert repr(evaluation) == f"DuckEvaluation(filepath={str(script_file)!r}, duck_score=80)"
    assert "Score: 80/100" in str(evaluation)
    assert "missing ops: 1" in str(evaluation)


def test_comparison_operators(make_eval):
    low, high, same = make_eval(40), make_eval(90), make_eval(40)
    assert low < high and high > low
    assert low <= same and low >= same
    assert low == same and low != high


def test_evaluations_sort_by_score(make_eval):
    scores = [e.duck_score for e in sorted([make_eval(90), make_eval(10), make_eval(55)])]
    assert scores == [10, 55, 90]


def test_comparing_with_other_types(make_eval):
    assert (make_eval(50) == 50) is False
    with pytest.raises(TypeError):
        make_eval(50) < 50


@pytest.mark.parametrize("bad_score", [0, -5, 101, 1000])
def test_score_outside_1_to_100_is_rejected(make_eval, bad_score):
    with pytest.raises(ValueError):
        make_eval(bad_score)


def test_explanation_property_is_trimmed_and_read_only(script_file):
    artifact = ScriptArtifact(str(script_file))
    evaluation = DuckEvaluation(artifact, DuckRubric(), "  hello duck  ", 50)
    assert evaluation.explanation == "hello duck"
    with pytest.raises(AttributeError):
        evaluation.explanation = "changed"


def test_none_explanation_becomes_empty_string(script_file):
    artifact = ScriptArtifact(str(script_file))
    assert DuckEvaluation(artifact, DuckRubric(), None, 10).explanation == ""


def test_duck_tier_property_matches_summary(make_eval):
    evaluation = make_eval(75)
    assert evaluation.duck_tier == evaluation.summary()["duck_tier"] == "🦆🦆"