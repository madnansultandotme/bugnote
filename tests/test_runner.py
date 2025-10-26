from __future__ import annotations

from bugnote.runner import run_script


def test_run_script_captures_stdout(tmp_path):
    script = tmp_path / "script.py"
    script.write_text(
        """
print("hello")
"""
    )

    result = run_script(str(script), use_plugins=False)

    assert result.exit_code == 0
    assert result.stdout.strip() == "hello"
    assert result.enhanced_exception is None


def test_run_script_handles_exception(tmp_path):
    script = tmp_path / "script.py"
    script.write_text(
        """
raise RuntimeError("failure")
"""
    )

    result = run_script(str(script), use_plugins=False, context_lines=0)

    assert result.exit_code == 1
    assert result.enhanced_exception is not None
    assert result.enhanced_exception.exception_type == "RuntimeError"



def test_run_script_captures_stderr(tmp_path):
    script = tmp_path / "script.py"
    script.write_text(
        """
import sys
print("out")
sys.stderr.write("err\\n")
 """
    )

    result = run_script(str(script), use_plugins=False)

    assert result.stdout.strip() == "out"
    assert result.stderr.strip() == "err"
