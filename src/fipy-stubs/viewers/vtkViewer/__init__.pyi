from collections.abc import Mapping

from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _MeshVarT
from fipy.viewers.viewer import _Limit, _OneOrMore
from fipy.viewers.vtkViewer.vtkCellViewer import VTKCellViewer as VTKCellViewer
from fipy.viewers.vtkViewer.vtkFaceViewer import VTKFaceViewer as VTKFaceViewer

__all__ = ["VTKViewer", "VTKCellViewer", "VTKFaceViewer"]

# VTKViewer gives a VTKCellViewer if there is a cell variable, and else a
# VTKFaceViewer.
def VTKViewer(
    vars: _OneOrMore[_MeshVarT], title: str | None = None, limits: Mapping[str, _Limit] = {}, **kwlimits: _Limit
) -> VTKCellViewer | VTKFaceViewer: ...
