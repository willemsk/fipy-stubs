from _typeshed import Incomplete
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm

__all__ = ['FaceTerm']

class FaceTerm(_NonDiffusionTerm):
    coeffMatrix: Incomplete
    def __init__(self, coeff: float = 1.0, var=None) -> None: ...
