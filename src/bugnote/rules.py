"""Rule-loading utilities for BugNote."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Mapping, Optional

DEFAULT_RULES: Dict[str, str] = {
    "ZeroDivisionError": "You're dividing by zero. Ensure the denominator is not zero before dividing.",
    "KeyError": "Check if the key exists in the mapping before access. Consider using dict.get().",
    "TypeError": "Confirm that the operands involved in an operation support the requested behaviour.",
    "IndexError": "You attempted to access an out-of-range index. Validate the sequence length first.",
    "FileNotFoundError": "Verify that the file path is correct and that the file exists before opening it.",
    "ModuleNotFoundError": "Ensure the module is installed and available on PYTHONPATH.",
    "NameError": "The referenced name is undefined. Check for typos and ensure declarations come first.",
    "AttributeError": "The object lacks the requested attribute. Inspect the object's type and supported API.",
    "ValueError": "The provided value has the right type but an invalid value. Validate inputs prior to use.",
    "ImportError": "An import failed. Look for cyclic imports or missing modules within the package.",
    "IndentationError": "Python relies on indentation. Ensure spacing is consistent across the file.",
    "SyntaxError": "The code cannot be parsed. Review surrounding lines for missing symbols or keywords.",
}


def load_rules(file_path: Optional[str] = None) -> Dict[str, str]:
    """Load rules from ``file_path`` and merge them with the defaults."""
    rules: Dict[str, str] = dict(DEFAULT_RULES)

    if file_path is None:
        return rules

    path = Path(file_path)
    if not path.exists():
        return rules

    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return rules

    if isinstance(payload, Mapping):
        rules.update({str(key): str(value) for key, value in payload.items()})

    return rules


def merge_rules(*rule_sets: Mapping[str, str]) -> Dict[str, str]:
    """Merge multiple rule dictionaries with later ones taking precedence."""
    merged: Dict[str, str] = {}
    for rule_set in rule_sets:
        merged.update({str(key): str(value) for key, value in rule_set.items()})
    return merged
