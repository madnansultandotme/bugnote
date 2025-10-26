from __future__ import annotations

import pytest

from bugnote.enhancer import build_enhanced_exception


def _raise_value_error() -> None:
    raise ValueError("boom")


def test_build_enhanced_exception_captures_context(tmp_path):
    script = tmp_path / "script.py"
    script.write_text(
        """
value = 10
if value:
    raise ValueError("boom")
"""
    )

    enhanced = None
    try:
        exec(script.read_text(), {})
    except ValueError as exc:
        enhanced = build_enhanced_exception(exc, context_lines=1)

    assert enhanced is not None
    assert enhanced.exception_type == "ValueError"
    assert "boom" in enhanced.message
    assert enhanced.contexts


def test_build_enhanced_exception_rejects_negative_context():
    with pytest.raises(ValueError):
        try:
            _raise_value_error()
        except ValueError as exc:
            build_enhanced_exception(exc, context_lines=-1)
