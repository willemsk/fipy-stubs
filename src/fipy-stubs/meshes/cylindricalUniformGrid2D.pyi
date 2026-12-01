from fipy.meshes.uniformGrid2D import UniformGrid2D

__all__ = ['CylindricalUniformGrid2D']

class CylindricalUniformGrid2D(UniformGrid2D):
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx: int = 1, ny: int = 1, origin=((0,), (0,)), overlap: int = 2, communicator=..., *args, **kwargs) -> None: ...
    @property
    def cellVolumes(self): ...
