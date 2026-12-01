from fipy.terms.cellTerm import CellTerm

__all__ = ['SourceTerm']

class SourceTerm(CellTerm):
    def __init__(self, coeff: float = 0.0, var=None) -> None: ...
