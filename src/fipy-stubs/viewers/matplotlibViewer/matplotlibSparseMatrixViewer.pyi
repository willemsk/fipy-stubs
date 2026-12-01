from _typeshed import Incomplete

__all__ = ['MatplotlibSparseMatrixViewer']

class MatplotlibSparseMatrixViewer:
    title: Incomplete
    L_width: float
    margin: Incomplete
    b_width: Incomplete
    c_width: Incomplete
    buffer: Incomplete
    aspect: Incomplete
    id: Incomplete
    def __init__(self, title: str = 'Sparsity') -> None: ...
    def plot(self, matrix, RHSvector, log: str = 'auto'): ...
