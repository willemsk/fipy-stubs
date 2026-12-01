from _typeshed import Incomplete
from fipy.meshes.mesh import Mesh

__all__ = ['NonUniformGrid3D']

class NonUniformGrid3D(Mesh):
    args: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, dz: float = 1.0, nx=None, ny=None, nz=None, overlap: int = 2, communicator=..., _RepresentationClass=..., _TopologyClass=...) -> None: ...
