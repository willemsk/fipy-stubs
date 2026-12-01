from _typeshed import Incomplete
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm

__all__ = ['FirstOrderAdvectionTerm']

class FirstOrderAdvectionTerm(_NonDiffusionTerm):
    geomCoeff: Incomplete
    def __init__(self, coeff=None) -> None: ...
