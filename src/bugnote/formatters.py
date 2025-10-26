"""Helpers for presenting BugNote output in various formats."""
from __future__ import annotations

import json
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.text import Text
from rich.traceback import Traceback

from .models import BugNoteResult, EnhancedException


def render_rich(
    enhanced: EnhancedException,
    *,
    console: Optional[Console] = None,
    context_lines: int = 5,
) -> None:
    """Pretty-print an enhanced exception using Rich."""
    console = console if console is not None else Console()

    if enhanced.exception is not None:
        console.print(
            Traceback.from_exception(
                type(enhanced.exception),
                enhanced.exception,
                enhanced.exception.__traceback__,
                show_locals=True,
                extra_lines=context_lines,
                theme="monokai",
            )
        )
    else:
        console.print(Text(enhanced.traceback, style="bold red"))

    console.print(
        Panel.fit(
            Text(
                f"💡 Suggestion for {enhanced.exception_type}:\n{enhanced.suggestion}",
                style="yellow",
            ),
            title="BugNote Hint",
            border_style="green",
        )
    )

    if enhanced.notes:
        console.print(
            Panel.fit(
                Text("\n".join(enhanced.notes), style="italic magenta"),
                title="Additional Notes",
                border_style="magenta",
            )
        )

    for context in enhanced.contexts:
        syntax = Syntax(
            context.code,
            "python",
            theme="monokai",
            line_numbers=True,
            start_line=context.start_line,
            highlight_lines={context.lineno},
        )
        console.print(
            Panel.fit(
                syntax,
                title=f"{context.filename} • {context.function}() • line {context.lineno}",
                border_style="cyan",
            )
        )


def format_json(result: BugNoteResult, *, indent: int = 2) -> str:
    """Serialise a :class:`BugNoteResult` to JSON."""
    return json.dumps(result.as_dict(), indent=indent)


def format_markdown(result: BugNoteResult) -> str:
    """Render a :class:`BugNoteResult` in Markdown."""
    if result.enhanced_exception is None:
        return "\n".join(
            [
                "# BugNote Report",
                "",
                f"*Exit code*: `{result.exit_code}`",
                "",
                "*No exception captured.*",
            ]
        )

    enhanced = result.enhanced_exception
    lines = [
        "# BugNote Report",
        "",
        f"*Exit code*: `{result.exit_code}`",
        f"*Exception*: `{enhanced.exception_type}`",
        f"*Message*: `{enhanced.message}`",
        "",
        "## Suggestion",
        "",
        enhanced.suggestion,
        "",
    ]

    if enhanced.notes:
        lines.extend(["## Notes", "", *enhanced.notes, ""])

    lines.extend([
        "## Traceback",
        "",
        "```",
        enhanced.traceback.strip(),
        "```",
    ])

    if enhanced.contexts:
        lines.append("")
        lines.append("## Code Context")
        lines.append("")
        for context in enhanced.contexts:
            lines.extend(
                [
                    f"### {context.filename} (line {context.lineno})",
                    "",
                    "```python",
                    context.code,
                    "```",
                    "",
                ]
            )

    return "\n".join(lines)
