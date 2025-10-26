"""Core data models for BugNote exception enhancement."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(slots=True)
class CodeContext:
    """Snippet of source code surrounding the point where an exception occurred."""

    filename: str
    function: str
    lineno: int
    start_line: int
    end_line: int
    code: str

    def as_dict(self) -> dict:
        """Return a JSON-serialisable representation."""
        return {
            "filename": self.filename,
            "function": self.function,
            "lineno": self.lineno,
            "start_line": self.start_line,
            "end_line": self.end_line,
            "code": self.code,
        }


@dataclass(slots=True)
class EnhancedException:
    """Structured representation of an enhanced exception."""

    exception_type: str
    message: str
    suggestion: str
    traceback: str
    contexts: List[CodeContext] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    exception: Optional[BaseException] = field(default=None, repr=False, compare=False)

    def as_dict(self) -> dict:
        """Return a JSON-serialisable representation."""
        return {
            "exception_type": self.exception_type,
            "message": self.message,
            "suggestion": self.suggestion,
            "traceback": self.traceback,
            "contexts": [ctx.as_dict() for ctx in self.contexts],
            "notes": self.notes,
        }


@dataclass(slots=True)
class BugNoteResult:
    """Outcome of executing a Python script under BugNote supervision."""

    exit_code: int
    stdout: str
    stderr: str
    enhanced_exception: Optional[EnhancedException] = None

    def as_dict(self) -> dict:
        """Return a JSON-serialisable representation."""
        payload = {
            "exit_code": self.exit_code,
            "stdout": self.stdout,
            "stderr": self.stderr,
        }
        if self.enhanced_exception is not None:
            payload["exception"] = self.enhanced_exception.as_dict()
        return payload
