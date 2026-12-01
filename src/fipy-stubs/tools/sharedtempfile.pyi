from tempfile import _TemporaryFileWrapper

from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["SharedTemporaryFile"]

def SharedTemporaryFile(
    mode: str = "w+b",
    buffering: int = -1,
    encoding: str | None = None,
    newline: str | None = None,
    suffix: str = "",
    prefix: str = ...,
    dir: str | None = None,
    delete: bool = True,
    communicator: CommWrapper = ...,
) -> _TemporaryFileWrapper[str] | _TemporaryFileWrapper[bytes]: ...
