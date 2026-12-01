from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["write", "read"]

# Without a filename, write makes a temporary file and gives its file
# descriptor and name.
def write(
    data: object, filename: str | None = None, extension: str = "", communicator: CommWrapper = ...
) -> tuple[int, str] | None: ...
def read(
    filename: str, fileobject: int | None = None, communicator: CommWrapper = ..., mesh_unmangle: bool = False
) -> object: ...
