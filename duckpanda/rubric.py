"""Scoring rubric for evaluating student rubber-duck explanations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from .evaluation import DuckEvaluation

if TYPE_CHECKING:
    from .codeartifact import CodeArtifact

# Each pandas operation maps to the plain-English terms that show a student explained it.
OPERATION_KEYWORDS: dict[str, list[str]] = {
    "read_csv": ["read_csv", "csv", "load"],
    "read_excel": ["read_excel", "excel"],
    "read_json": ["read_json", "json"],
    "dropna": ["dropna", "remove rows", "removes rows", "drop rows", "drops rows"],
    "fillna": ["fillna", "fill", "impute", "replace missing"],
    "drop_duplicates": ["drop_duplicates", "duplicate", "repeated"],
    "duplicated": ["duplicated"],
    "replace": ["replace"],
    "drop": ["drop column", "drops column", "remove column", "removes column"],
    "rename": ["rename"],
    "astype": ["astype", "data type", "dtype", "convert"],
    "isna": ["isna", "isnull"],
    "notna": ["notna", "notnull"],
    "groupby": ["groupby", "group", "aggregate"],
    "merge": ["merge", "join", "combine"],
    "sort_values": ["sort_values", "sort"],
    "reset_index": ["reset_index", "reset", "index"],
}


@dataclass
class DuckRubric:
    """Evaluates an explanation against operations detected in a code artifact."""

    min_words_per_op: int = 4

    def evaluate(self, artifact: CodeArtifact, explanation: str) -> DuckEvaluation:
        """Score an explanation and return a DuckEvaluation result."""
        ops = artifact.parse_operations()
        cleaned_explanation = (explanation or "").strip().lower()
        words = cleaned_explanation.split()

        if not ops:
            score = 100 if len(words) >= 5 else max(20, len(words) * 15)
            return DuckEvaluation(
                artifact=artifact,
                rubric=self,
                explanation=explanation,
                duck_score=min(100, int(score)),
                missing_ops=[],
            )

        covered_ops: list[str] = []
        missing_ops: list[str] = []

        for op in ops:
            terms = OPERATION_KEYWORDS.get(op, [op, op.replace("_", " ")])
            if any(term in cleaned_explanation for term in terms):
                covered_ops.append(op)
            else:
                missing_ops.append(op)

        coverage_ratio = len(covered_ops) / len(ops)
        coverage_points = round(75 * coverage_ratio)

        expected_depth = max(1, len(ops)) * self.min_words_per_op
        depth_ratio = min(len(words) / expected_depth, 1.0)
        depth_points = round(25 * depth_ratio)

        total_score = max(1, min(100, coverage_points + depth_points))

        return DuckEvaluation(
            artifact=artifact,
            rubric=self,
            explanation=explanation,
            duck_score=total_score,
            missing_ops=missing_ops,
        )