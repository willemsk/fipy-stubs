from fipy.terms.sourceTerm import SourceTerm

__all__ = ['ImplicitSourceTerm']

class ImplicitSourceTerm(SourceTerm):
    def __init__(self, coeff: float = 1.0, var=None) -> None: ...
