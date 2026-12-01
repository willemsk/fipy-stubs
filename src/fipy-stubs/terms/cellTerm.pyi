from _typeshed import Incomplete
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm

__all__ = ['CellTerm']

class CellTerm(_NonDiffusionTerm):
    coeffVectors: Incomplete
    def __init__(self, coeff: float = 1.0, var=None) -> None: ...

class __CellTerm(CellTerm): ...
