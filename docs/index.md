# BugNote Documentation

Welcome to the BugNote documentation. This short guide explains the core concepts and
provides links to resources for contributors.

## Overview

BugNote augments Python exceptions with contextual information, actionable suggestions, and
rich terminal rendering. It comprises three primary layers:

1. **Runner** – executes a target script and captures stdout/stderr.
2. **Enhancer** – builds a structured representation of the raised exception.
3. **Formatters** – output the enhanced information as Rich text, Markdown, or JSON.

## Requirements

- Python 3.8+
- Optional tooling: `pytest`, `ruff`, `mkdocs` (install via `pip install -e .[dev,docs]`).

## Command Reference

```bash
bugnote run script.py --context 7 --markdown
bugnote add-rule ValueError --message "Check input for non-numeric values."
bugnote rules --file custom_rules.json
```

## Extending BugNote

1. Create a class inheriting from `BugNotePlugin`.
2. Register the plugin via the `bugnote.plugins` entry-point group in your package.
3. The plugin's `apply` method receives structured exception data and may append notes or
   alter suggestions.

Refer to `plugin.py` for documentation on the plugin protocol.

## Project Layout

```
.
├── src/bugnote/      # Application source code
├── tests/            # Unit tests
├── docs/             # Documentation (this folder)
├── pyproject.toml    # Build system configuration
└── README.md         # Project overview
```

## Building the Docs

```bash
mkdocs serve
```

This command launches a local server so you can preview changes while editing documentation.
