from _typeshed import Incomplete
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D

__all__ = ['CylindricalNonUniformGrid1D']

class CylindricalNonUniformGrid1D(NonUniformGrid1D):
    origin: Incomplete
    def __init__(self, dx: float = 1.0, nx=None, origin=(0,), overlap: int = 2, communicator=..., *args, **kwargs) -> None: ...
    def __mul__(self, factor): ...
