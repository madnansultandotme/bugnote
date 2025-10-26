"""Generate structured information about Python exceptions."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple
import traceback

from .models import CodeContext, EnhancedException
from .rules import load_rules


def build_enhanced_exception(
    exc: BaseException,
    *,
    rules_path: Optional[str] = None,
    context_lines: int = 5,
) -> EnhancedException:
    """Construct an :class:`EnhancedException` from a raised exception."""
    if context_lines < 0:
        raise ValueError("context_lines must be zero or a positive integer")

    rules = load_rules(rules_path)
    suggestion = rules.get(type(exc).__name__, "No specific suggestion found.")

    formatted_traceback = "".join(
        traceback.format_exception(type(exc), exc, exc.__traceback__)
    )

    contexts: list[CodeContext] = []
    for frame in traceback.extract_tb(exc.__traceback__):
        if frame.lineno is None:
            continue
        snippet = _read_snippet(Path(frame.filename), frame.lineno, context_lines)
        if snippet is None:
            continue
        start_line, end_line, code = snippet
        contexts.append(
            CodeContext(
                filename=str(Path(frame.filename).resolve()),
                function=frame.name,
                lineno=frame.lineno,
                start_line=start_line,
                end_line=end_line,
                code=code,
            )
        )

    return EnhancedException(
        exception_type=type(exc).__name__,
        message=str(exc),
        suggestion=suggestion,
        traceback=formatted_traceback,
        contexts=contexts,
        exception=exc,
    )


def _read_snippet(
    path: Path,
    lineno: int,
    context_lines: int,
) -> Optional[Tuple[int, int, str]]:
    """Read a source snippet around ``lineno`` from ``path``."""
    if not path.exists() or not path.is_file():
        return None

    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return None

    if lineno < 1:
        return None

    start_index = max(lineno - context_lines - 1, 0)
    end_index = min(lineno + context_lines, len(lines))
    code_block = "\n".join(lines[start_index:end_index])

    return start_index + 1, end_index, code_block
