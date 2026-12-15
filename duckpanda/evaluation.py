"""Evaluation result model and score comparison for rubber-duck explanations."""

from __future__ import annotations

from functools import total_ordering
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .codeartifact import CodeArtifact
    from .rubric import DuckRubric


@total_ordering
class DuckEvaluation:
    """The result of scoring a student's explanation of pandas code.

    An evaluation *has a* ``CodeArtifact`` (the code that was explained) and
    *has a* ``DuckRubric`` (the rubric that graded it). Evaluations can be
    compared by score, which makes it easy to track improvement between drafts.
    """

    MIN_SCORE = 1
    MAX_SCORE = 100
    TIER_THREE_DUCKS = 90
    TIER_TWO_DUCKS = 70

    def __init__(
        self,
        artifact: CodeArtifact,
        rubric: DuckRubric,
        explanation: str | None,
        duck_score: int,
        missing_ops: list[str] | None = None,
    ) -> None:
        """Store the evaluation result.

        Args:
            artifact: The loaded .py or .ipynb code artifact that was evaluated.
            rubric: The rubric instance that produced the score.
            explanation: The student's explanation text. ``None`` is treated as empty.
            duck_score: The duck score, from 1 to 100.
            missing_ops: Pandas operations the explanation did not cover.

        Raises:
            ValueError: If ``duck_score`` is outside the 1-100 range.
        """
        score = int(duck_score)
        if not self.MIN_SCORE <= score <= self.MAX_SCORE:
            raise ValueError(
                f"duck_score must be between {self.MIN_SCORE} and {self.MAX_SCORE}, got {score}."
            )

        self._artifact = artifact
        self._rubric = rubric
        self._explanation = (explanation or "").strip()
        self._duck_score = score
        self._missing_ops = list(missing_ops) if missing_ops is not None else []

    @property
    def duck_score(self) -> int:
        """Read-only access to the 1-100 duck score."""
        return self._duck_score

    @property
    def missing_ops(self) -> list[str]:
        """Read-only access to a copy of the list of missed pandas operations."""
        return list(self._missing_ops)

    @property
    def explanation(self) -> str:
        """Read-only access to the cleaned (whitespace-trimmed) explanation text."""
        return self._explanation

    @property
    def duck_tier(self) -> str:
        """Read-only duck emoji tier for the score (1 to 3 ducks)."""
        return self._duck_tier()

    def _duck_tier(self) -> str:
        """Return a duck emoji tier string based on the duck score."""
        if self._duck_score >= self.TIER_THREE_DUCKS:
            return "🦆🦆🦆"
        if self._duck_score >= self.TIER_TWO_DUCKS:
            return "🦆🦆"
        return "🦆"

    def summary(self) -> dict[str, Any]:
        """Return a dictionary with the file path, score, tier and missing operations."""
        return {
            "filepath": self._artifact.filepath,
            "duck_score": self._duck_score,
            "duck_tier": self._duck_tier(),
            "missing_operations": list(self._missing_ops),
        }

    def __repr__(self) -> str:
        """Return a technical representation, e.g. DuckEvaluation(filepath='clean.py', duck_score=85)."""
        return (
            f"DuckEvaluation(filepath={self._artifact.filepath!r}, "
            f"duck_score={self._duck_score!r})"
        )

    def __str__(self) -> str:
        """Return a readable one-line summary for print()."""
        missing_count = len(self._missing_ops)
        return (
            f"[{self._duck_tier()}] {self._artifact.filepath} - "
            f"Score: {self._duck_score}/100 | missing ops: {missing_count}"
        )

    def __eq__(self, other: object) -> bool:
        """Return True if both evaluations have the same duck score."""
        if not isinstance(other, DuckEvaluation):
            return NotImplemented
        return self._duck_score == other._duck_score

    def __lt__(self, other: object) -> bool:
        """Return True if this evaluation scored lower than ``other``."""
        if not isinstance(other, DuckEvaluation):
            return NotImplemented
        return self._duck_score < other._duck_score

    # Evaluations compare by score only, so two different files can be "equal".
    # Hashing by score would be misleading, so evaluations are deliberately unhashable.
    __hash__ = None  # type: ignore[assignment]