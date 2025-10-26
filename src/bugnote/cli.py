"""Command-line interface for BugNote."""
from __future__ import annotations

import json
from pathlib import Path
from typing import List, Optional

import click
from rich.console import Console
from rich.table import Table
from rich.text import Text

from . import __version__
from .formatters import format_json, format_markdown, render_rich
from .runner import run_script
from .rules import load_rules

console = Console()


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(version=__version__)
def main() -> None:
    """Enhance Python error messages with contextual, actionable guidance."""


@main.command()
@click.argument("script", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option("--rules", type=click.Path(exists=True, path_type=Path), help="Path to a custom rules JSON file.")
@click.option("--context", type=int, default=5, show_default=True, help="Number of context lines to display around the error.")
@click.option("--json", "as_json", is_flag=True, help="Emit output as JSON rather than rich text.")
@click.option("--markdown", is_flag=True, help="Emit output as Markdown rather than rich text.")
@click.option("--log", type=click.Path(path_type=Path), help="Write BugNote output to the specified file.")
@click.option("--ignore", type=str, help="Comma-separated list of exception types to ignore.")
@click.option("--no-plugins", is_flag=True, help="Disable third-party BugNote plugins during execution.")
def run(
    script: Path,
    rules: Optional[Path],
    context: int,
    as_json: bool,
    markdown: bool,
    log: Optional[Path],
    ignore: Optional[str],
    no_plugins: bool,
) -> None:
    """Run SCRIPT with BugNote enhancement enabled."""
    ignored = [item.strip() for item in (ignore or "").split(",") if item.strip()]

    result = run_script(
        str(script),
        rules_path=str(rules) if rules else None,
        context_lines=context,
        ignore_exceptions=ignored,
        use_plugins=not no_plugins,
    )

    if result.stdout:
        click.echo(result.stdout, nl=False)
    if result.stderr:
        click.echo(result.stderr, nl=False)

    output_chunks: List[str] = []

    if result.enhanced_exception:
        if as_json:
            output_chunks.append(format_json(result))
        elif markdown:
            output_chunks.append(format_markdown(result))
        else:
            render_rich(result.enhanced_exception, console=console, context_lines=context)
    elif result.exit_code != 0:
        console.print(Text("Script exited with a non-zero status code.", style="bold red"))

    if output_chunks:
        payload = "\n".join(output_chunks)
        click.echo(payload)
        if log:
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(payload, encoding="utf-8")
    elif log and result.enhanced_exception:
        # Rich output was displayed on the console; persist as Markdown for log readability.
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(format_markdown(result), encoding="utf-8")

    raise SystemExit(result.exit_code)


@main.command(name="add-rule")
@click.argument("exception_type")
@click.option("--message", prompt=True, help="Message to associate with the exception type.")
@click.option(
    "--file",
    "rules_file",
    default=Path("bugnote_custom_rules.json"),
    type=click.Path(path_type=Path),
    show_default=True,
    help="Destination JSON file for custom rules.",
)
def add_rule(exception_type: str, message: str, rules_file: Path) -> None:
    """Add or update a custom rule."""
    if rules_file.exists():
        try:
            rules = json.loads(rules_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            rules = {}
    else:
        rules = {}
    rules[exception_type] = message
    rules_file.parent.mkdir(parents=True, exist_ok=True)
    rules_file.write_text(json.dumps(rules, indent=4) + "\n", encoding="utf-8")
    console.print(
        Text(f"Rule for '{exception_type}' saved to {rules_file}.", style="bold green")
    )


@main.command(name="rules")
@click.option("--file", "rules_file", type=click.Path(exists=True, path_type=Path), help="Optional custom rules file to display.")
def list_rules(rules_file: Optional[Path]) -> None:
    """Show the active ruleset."""
    rules = load_rules(str(rules_file)) if rules_file else load_rules()
    if not rules:
        console.print(Text("No rules available.", style="yellow"))
        return

    table = Table(title="BugNote Rules")
    table.add_column("Exception")
    table.add_column("Message", overflow="fold")

    for name, message in sorted(rules.items()):
        table.add_row(name, message)

    console.print(table)


if __name__ == "__main__":  # pragma: no cover
    main()
