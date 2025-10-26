from __future__ import annotations

from pathlib import Path

from click.testing import CliRunner

from bugnote import __version__
from bugnote.cli import main


def test_cli_version_option():
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.output


def test_cli_run_json_output(tmp_path):
    script = tmp_path / "script.py"
    script.write_text("raise ValueError('boom')\n")

    runner = CliRunner()
    result = runner.invoke(main, ["run", str(script), "--json"])

    assert result.exit_code == 1
    assert "exception" in result.output
    assert "ValueError" in result.output
