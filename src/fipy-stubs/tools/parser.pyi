__all__ = ["parse"]

# parse gives the value of the command line option, with the type that
# optparse makes from the "type" and "action" arguments.
def parse(larg: str, action: str | None = None, type: str | None = None, default: object = None) -> object: ...
