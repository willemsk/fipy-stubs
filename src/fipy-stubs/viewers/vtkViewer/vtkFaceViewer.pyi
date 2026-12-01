from collections.abc import Mapping, Sequence

from fipy._typing import AnyUnit
from fipy.variables.faceVariable import FaceVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _MeshVars
from fipy.viewers.viewer import _Limit
from fipy.viewers.vtkViewer.vtkViewer import VTKViewer

__all__ = ["VTKFaceViewer"]

# The viewer keeps the face variables. It raises TypeError if there are none.
class VTKFaceViewer(VTKViewer):
    def __init__(
        self, vars: _MeshVars, title: str | None = None, limits: Mapping[str, _Limit] = {}, **kwlimits: _Limit
    ) -> None: ...
    @property
    def vars(self) -> Sequence[FaceVariable[AnyUnit]]: ...
