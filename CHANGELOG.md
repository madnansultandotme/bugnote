# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2025-10-27

### Added
- Reorganised project into a `src/` layout with modern packaging metadata.
- Structured exception model with JSON and Markdown export formats.
- Plugin discovery via entry points and additional note handling.
- Rich CLI improvements including `rules` subcommand and logging behaviour.
- Contributor documentation (`README`, `CONTRIBUTING`, `CODE_OF_CONDUCT`).
- Test, lint, coverage, and docs configuration in `pyproject.toml`.

### Changed
- Enhanced default troubleshooting guidance and syntax-highlighted code context rendering.
- Raised minimum supported Python version to 3.8.

### Removed
- Legacy `setup.cfg` packaging configuration and pre-refactor module layout.
