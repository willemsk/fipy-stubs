from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D

__all__ = ['PeriodicGrid1D']

class PeriodicGrid1D(NonUniformGrid1D):
    def __init__(self, dx: float = 1.0, nx=None, overlap: int = 2, *args, **kwargs) -> None: ...
    @property
    def cellCenters(self): ...
