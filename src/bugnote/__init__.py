"""BugNote package metadata."""
from __future__ import annotations

try:
    from importlib.metadata import PackageNotFoundError, version
except ImportError:  # pragma: no cover
    from importlib_metadata import PackageNotFoundError, version  # type: ignore


try:
    __version__ = version("bugnote")
except PackageNotFoundError:  # pragma: no cover - package not installed
    __version__ = "0.0.0"


__all__ = ["__version__"]
