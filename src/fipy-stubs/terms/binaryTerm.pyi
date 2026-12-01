from typing_extensions import Self

from fipy.terms.abstractBinaryTerm import _AbstractBinaryTerm

__all__: list[str] = []

__docformat__: str

# The sum of two terms, for example the result of TransientTerm() ==
# DiffusionTerm(). It is one equation.
class _BinaryTerm(_AbstractBinaryTerm):
    def __mul__(self, other: float) -> Self: ...
    def __rmul__(self, other: float) -> Self: ...
