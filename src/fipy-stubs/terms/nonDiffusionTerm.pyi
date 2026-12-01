from typing_extensions import Self

from fipy.terms.unaryTerm import _UnaryTerm

__all__: list[str] = []

__docformat__: str

class _NonDiffusionTerm(_UnaryTerm):
    def __neg__(self) -> Self: ...
    def __mul__(self, other: float) -> Self: ...
    def __rmul__(self, other: float) -> Self: ...

class __NonDiffusionTerm(_NonDiffusionTerm): ...
