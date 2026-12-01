from fipy.terms.explicitSourceTerm import _ExplicitSourceTerm
from fipy.terms.term import Term

__all__ = ["ResidualTerm"]

class ResidualTerm(_ExplicitSourceTerm):
    equation: Term
    underRelaxation: float
    def __init__(self, equation: Term, underRelaxation: float = 1.0) -> None: ...
