from _typeshed import Incomplete
from fipy.meshes.mesh2D import Mesh2D

__all__ = ['NonUniformGrid2D']

class NonUniformGrid2D(Mesh2D):
    args: Incomplete
    scale: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx=None, ny=None, overlap: int = 2, communicator=..., _RepresentationClass=..., _TopologyClass=...) -> None: ...
