from fipy._typing import AnyUnit
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import _Coeff

__all__ = ["FirstOrderAdvectionTerm"]

class FirstOrderAdvectionTerm(_NonDiffusionTerm):
    # The velocity on the faces.
    def __init__(self, coeff: _Coeff | None = None) -> None: ...
