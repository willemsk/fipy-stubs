from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ['DummyComm']

class DummyComm(CommWrapper):
    @property
    def procID(self): ...
    @property
    def Nproc(self): ...
