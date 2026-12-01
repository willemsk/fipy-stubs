from _typeshed import Incomplete
from fipy.meshes.mesh2D import Mesh2D

__all__ = ['SkewedGrid2D']

class SkewedGrid2D(Mesh2D):
    args: Incomplete
    nx: Incomplete
    ny: Incomplete
    dx: Incomplete
    dy: Incomplete
    grid: Incomplete
    numberOfVertices: Incomplete
    scale: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx=None, ny: int = 1, rand: int = 0, *args, **kwargs) -> None: ...
    @property
    def physicalShape(self): ...
    @property
    def shape(self): ...
