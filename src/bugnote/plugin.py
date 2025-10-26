"""Plugin loading and interfaces for BugNote."""
from __future__ import annotations

from abc import ABC, abstractmethod
from importlib import metadata
from typing import List, Sequence

from .models import EnhancedException


class BugNotePlugin(ABC):
    """Base class for all BugNote plugins."""

    name: str = "bugnote-plugin"

    @abstractmethod
    def enhance(self, enhanced: EnhancedException) -> None:
        """Modify the enhanced exception in-place."""


def load_plugins(group: str = "bugnote.plugins") -> List[BugNotePlugin]:
    """Discover plugins registered under the given entry-point group."""
    discovered: List[BugNotePlugin] = []

    entry_points = metadata.entry_points()
    if hasattr(entry_points, "select"):
        candidates = entry_points.select(group=group)
    else:  # pragma: no cover - Python <3.10 compatibility
        candidates = entry_points.get(group, [])  # type: ignore[attr-defined]

    for entry_point in candidates:
        plugin_obj = entry_point.load()
        if isinstance(plugin_obj, type) and issubclass(plugin_obj, BugNotePlugin):
            discovered.append(plugin_obj())
        elif isinstance(plugin_obj, BugNotePlugin):
            discovered.append(plugin_obj)
    return discovered


def apply_plugins(
    enhanced: EnhancedException,
    plugins: Sequence[BugNotePlugin],
) -> None:
    """Run the provided plugins against ``enhanced``."""
    for plugin in plugins:
        try:
            plugin.enhance(enhanced)
        except Exception as exc:  # pragma: no cover - defensive programming
            enhanced.notes.append(
                f"Plugin '{plugin.__class__.__name__}' failed: {exc}"
            )
