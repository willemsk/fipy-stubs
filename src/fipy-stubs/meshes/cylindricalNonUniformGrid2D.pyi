from _typeshed import Incomplete
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D

__all__ = ['CylindricalNonUniformGrid2D']

class CylindricalNonUniformGrid2D(NonUniformGrid2D):
    origin: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx=None, ny=None, origin=((0.0,), (0.0,)), overlap: int = 2, communicator=..., *args, **kwargs) -> None: ...
    def __mul__(self, factor): ...
