from _typeshed import Incomplete
from fipy.meshes.mesh1D import Mesh1D

__all__ = ['NonUniformGrid1D']

class NonUniformGrid1D(Mesh1D):
    args: Incomplete
    scale: Incomplete
    def __init__(self, dx: float = 1.0, nx=None, overlap: int = 2, communicator=..., _BuilderClass=..., _RepresentationClass=..., _TopologyClass=...) -> None: ...
