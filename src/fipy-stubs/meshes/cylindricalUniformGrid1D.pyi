from fipy.meshes.uniformGrid1D import UniformGrid1D

__all__ = ['CylindricalUniformGrid1D']

class CylindricalUniformGrid1D(UniformGrid1D):
    def __init__(self, dx: float = 1.0, nx: int = 1, origin=(0,), overlap: int = 2, communicator=..., *args, **kwargs) -> None: ...
    @property
    def cellVolumes(self): ...
