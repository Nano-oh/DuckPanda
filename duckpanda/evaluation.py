from __future__ import annotations
from functools import total_ordering
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
  from .codeartifact import CodeArtifact
  

@total_ordering 
class DuckEvaluation: 
  """The result and comparison for a student's pandas code explaination"""

  def __init__( self, artifact: CodeArtifact, rubric: DuckRubric, 
             explaination: str, duck_score: int, missing_ops: list[str] | none = none,) -> None:
               self._artifact: CodeArtifact = artifact
               self._rubric: DuckRubric = rubric
               self._explaination: str = explaination.strip()
               self._duck_score: int = int(duck_score)
               self._missing_ops: list[str] = (list(missing_ops) if missing_ops is not None else []
                                              )
  @property 
  def duck_score(self) -> int: 
    """Read-only access to the 1-100 duck score"""
    return self._duck_score

  @property
  def missing_ops(self) -> list [str]:
    """Read-only access to the list of missed pandas operations"""
    return list(self._missing_ops)

  def _duck_tier(self) -> str:
    """Return a duck emoji tier string based on the duck score"""
    if self._duck_score >= 90:
      return "🦆🦆🦆"
    if self._duck_score >= 70:
      return "🦆🦆🦆"
    return "🦆"

  def summary(self) -> dict[str, Any]:
    """Return a dictionary summary of the eval"""
    return {
      'filepath': self._artifact.filepath,
      'duck score': self._duck_score,
      'duck tier': self._duck_tier(),
      'missing operations': list(self._missing_ops),
    }

  def __repr__(self) -> str:
    return ( f"DuckEvaluation(filepath={self._artifact.filepath!r}," 
            f"duck score = {self._duck_score!r})")

  def __str__(self) -> str:
    missing_count = len(self._missing ops)
    return ( f" [{self._duck_tier()}] {self._artifact.filepath} - "
            f"Score: {self._duck_score}/100 | missing ops: {missing_count}")
    
  def __eq__ (self), other:object) -> bool:
    if not isinstance(other, DuckEvaluation):
      return NotImplemented
    return self._duck_score == other._duck_score
  def __lt__(Self, other: object) -> bool:
    if not isinstance(other, DuckEvaluation):
      return NotImplemented
    return self._duck_score < other._duck_score
  

