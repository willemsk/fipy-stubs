from fipy.viewers.viewer import AbstractViewer

__all__ = ['TSVViewer']

class TSVViewer(AbstractViewer):
    def __init__(self, vars, title=None, limits={}, **kwlimits) -> None: ...
    def plot(self, filename=None) -> None: ...
