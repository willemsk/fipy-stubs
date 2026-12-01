version_json: str

# The keys are "date", "dirty", "error", "full-revisionid" and "version".
def get_versions() -> dict[str, str | bool | None]: ...
