"""Execute Python scripts while surfacing friendlier error information."""
from __future__ import annotations

import io
import runpy
import sys
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Iterable, Optional, Sequence

from .enhancer import build_enhanced_exception
from .models import BugNoteResult, EnhancedException
from .plugin import BugNotePlugin, apply_plugins, load_plugins


def run_script(
    script_path: str,
    *,
    rules_path: Optional[str] = None,
    context_lines: int = 5,
    ignore_exceptions: Optional[Sequence[str]] = None,
    use_plugins: bool = True,
    extra_plugins: Optional[Sequence[BugNotePlugin]] = None,
) -> BugNoteResult:
    """Execute ``script_path`` and return an enriched result object."""
    path = Path(script_path)
    if not path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    ignore_exceptions = tuple(name.strip() for name in ignore_exceptions or ())

    stdout_buffer = io.StringIO()
    stderr_buffer = io.StringIO()
    enhanced: Optional[EnhancedException] = None
    exit_code = 0

    try:
        with redirect_stdout(stdout_buffer), redirect_stderr(stderr_buffer):
            runpy.run_path(str(path), run_name="__main__")
    except SystemExit as exc:  # pragma: no cover - delegated to script
        exit_code = exc.code if isinstance(exc.code, int) else 1
    except BaseException as exc:  # noqa: BLE001 - we need to trap all exceptions
        exc_name = type(exc).__name__
        if exc_name in ignore_exceptions:
            exit_code = 1
        else:
            enhanced = build_enhanced_exception(
                exc,
                rules_path=rules_path,
                context_lines=context_lines,
            )
            if use_plugins:
                plugins = load_plugins()
                if extra_plugins:
                    plugins = [*plugins, *extra_plugins]
                if plugins:
                    apply_plugins(enhanced, plugins)
            exit_code = 1
    else:
        exit_code = 0

    return BugNoteResult(
        exit_code=exit_code,
        stdout=stdout_buffer.getvalue(),
        stderr=stderr_buffer.getvalue(),
        enhanced_exception=enhanced,
    )
