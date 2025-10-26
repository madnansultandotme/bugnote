# Contributing to BugNote

Thanks for your interest in improving BugNote! This document describes the process for
reporting issues, proposing features, and submitting code.

## Code of Conduct

Participation in this project is governed by the [BugNote Code of Conduct](CODE_OF_CONDUCT.md).
Please read it to understand our community expectations.

## Getting Started

1. Fork the repository and clone your fork.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .[dev]
   ```
3. Install pre-commit hooks (optional but recommended):
   ```bash
   pre-commit install
   ```

## Reporting Issues

- Search existing issues before opening a new one.
- Provide detailed reproduction steps, expected behaviour, and actual results.
- Include environment details such as BugNote version, Python version, and OS.

## Making Changes

1. Create a feature branch describing your change:
   ```bash
   git checkout -b feat/improve-traceback-rendering
   ```
2. Make your changes following our style guidelines:
   - Keep functions small and focused.
   - Add docstrings or comments where behaviour is not obvious.
   - Write or update tests in `tests/`.
3. Run the quality checks:
   ```bash
   pytest
   ruff check src tests
   ```
4. Update documentation (README, docs/) if behaviour changes.
5. Commit using clear messages and open a pull request that references related issues.

## Pull Request Checklist

- [ ] Tests added or updated and passing.
- [ ] Linting passes locally.
- [ ] Documentation updated as needed.
- [ ] PR description explains the motivation and approach.

We aim to review pull requests within a few business days. Thank you for helping make
BugNote better for everyone!
