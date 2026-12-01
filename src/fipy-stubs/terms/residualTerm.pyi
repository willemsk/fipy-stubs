from _typeshed import Incomplete
from fipy.terms.explicitSourceTerm import _ExplicitSourceTerm

__all__ = ['ResidualTerm']

class ResidualTerm(_ExplicitSourceTerm):
    equation: Incomplete
    underRelaxation: Incomplete
    def __init__(self, equation, underRelaxation: float = 1.0) -> None: ...
