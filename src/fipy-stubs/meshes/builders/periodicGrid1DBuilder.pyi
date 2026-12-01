from fipy.meshes.builders.grid1DBuilder import _NonuniformGrid1DBuilder

__all__: list[str] = []

__docformat__: str

class _PeriodicGrid1DBuilder(_NonuniformGrid1DBuilder):
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...
