# BugNote

BugNote is a command-line helper that transforms Python tracebacks into rich, actionable
reports. It highlights the code that failed, suggests a next debugging step, and lets you
dump the output as Markdown or JSON for sharing with teammates.

## Features

- 👉 Syntax-highlighted tracebacks with local variables and context lines.
- 💡 Human-friendly suggestions drawn from a curated rule library.
- 🔌 Pluggable architecture – extend BugNote with entry-point based plugins.
- 🪵 Export enhanced reports as JSON or Markdown, or log them to disk.
- 🧪 Batteries-included tests, linting, and documentation tooling for contributors.

## Installation

```bash
pip install bugnote
```

For local development you can instead install from a cloned repository:

```bash
pip install -e .[dev]
```

## Usage

Run any Python script through BugNote:

```bash
bugnote run path/to/script.py
```

Common options:

- `--rules` – supply a custom JSON file with additional exception suggestions.
- `--context` – number of lines of code shown around the failing line (default: 5).
- `--json` / `--markdown` – emit structured output instead of rich terminal rendering.
- `--ignore` – comma-separated exception type names to suppress BugNote enhancements.
- `--no-plugins` – disable third-party plugin hooks for the session.

List the active ruleset:

```bash
bugnote rules --file custom_rules.json
```

Add a custom rule:

```bash
bugnote add-rule ValueError --message "Double-check user input for invalid values."
```

To run BugNote directly with Python:

```bash
python -m bugnote run demo.py
```

## Logging output

Use the `--log` option to capture BugNote's output. When rich formatting is used, a
Markdown report is persisted for readability; otherwise the emitted JSON/Markdown is
written verbatim.

## Development

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .[dev]
   ```
2. Run the test suite:
   ```bash
   pytest
   ```
3. Lint and format:
   ```bash
   ruff check src tests
   ```

### Documentation

Documentation lives in `docs/`. Build it locally with:

```bash
mkdocs serve
```

## Contributing

We welcome issues and pull requests! Please read `CONTRIBUTING.md` and make sure to
follow the `CODE_OF_CONDUCT.md` when interacting with the community.

## License

BugNote is released under the MIT License. See `LICENSE` for details.
