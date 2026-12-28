class ToolError(Exception):
    """A problem a maintainer can act on. The message names the service and location."""


def explain(error: Exception) -> str:
    """The message of our own errors. Any other error also needs its type to make sense."""
    return str(error) if isinstance(error, ToolError) else f"{type(error).__name__}: {error}"


class FetchError(ToolError):
    pass


class IndexFormatError(ToolError):
    pass


class ContractError(ToolError):
    pass


class LockError(ToolError):
    pass


class NormalizeError(ToolError):
    pass


class EmitError(ToolError):
    pass
