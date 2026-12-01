from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation

__docformat__: str

class _GridRepresentation(_AbstractRepresentation):
    def getstate(self): ...
    @staticmethod
    def setstate(mesh, state) -> None: ...

class _Grid1DRepresentation(_GridRepresentation):
    def repr(self): ...

class _Grid2DRepresentation(_GridRepresentation):
    def repr(self): ...

class _Grid3DRepresentation(_GridRepresentation):
    def repr(self): ...
