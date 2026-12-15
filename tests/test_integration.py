"""Integration test: the full load -> extract -> score -> compare workflow on the real sample notebook."""

from pathlib import Path

import pytest

from duckpanda.duckpanda import DuckRubric, NotebookArtifact, load_artifact

SAMPLE = Path(__file__).resolve().parent.parent / "sampledata" / "SLR.ipynb"

DRAFT_1 = "This notebook loads the condo data and fits a regression model."
DRAFT_2 = ("The notebook loads the condo prices with read_csv, then checks for missing values "
           "using isna and counts duplicated rows to make sure the data is clean.")
DRAFT_3 = (DRAFT_2 + " Later it will drop column price_usd from the correlations so only the "
           "predictors are ranked, and sort_values orders them from strongest to weakest. "
           "It uses reset_index to renumber the rows after selecting two columns, and groupby "
           "to group the units into floor area bins and aggregate the average price per bin.")

pytestmark = pytest.mark.skipif(not SAMPLE.exists(), reason="sampledata/SLR.ipynb not found")


def test_sample_notebook_loads_and_has_pandas_operations():
    artifact = load_artifact(str(SAMPLE))
    assert isinstance(artifact, NotebookArtifact)
    assert "read_csv" in artifact.parse_operations()


def test_revising_the_explanation_improves_the_score_and_shrinks_the_missing_list():
    artifact, rubric = load_artifact(str(SAMPLE)), DuckRubric()
    e1, e2, e3 = (rubric.evaluate(artifact, d) for d in (DRAFT_1, DRAFT_2, DRAFT_3))

    assert e1 < e2 < e3
    assert len(e1.missing_ops) > len(e2.missing_ops) > len(e3.missing_ops)
    assert e3.missing_ops == []
