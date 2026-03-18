# Project Context

## Purpose
DNS-Tester is a CLI tool for measuring and analyzing DNS query performance. It allows users to benchmark DNS resolution times, compare multiple DNS servers, and identify performance bottlenecks in DNS infrastructure.

## Tech Stack
- Python (async) - For efficient concurrent DNS queries
- uv - Modern Python package manager
- black + isort - Code formatting and import sorting
- pytest - Testing framework with full coverage

## Project Conventions

### Code Style
- **Formatter**: black (line length 88)
- **Import sorting**: isort (black profile)
- **Linting**: ruff
- **Type hints**: Required for all public functions
- **Docstrings**: Google style for modules and classes

### Architecture Patterns
- Modular CLI structure using argparse or click
- Async/await for concurrent DNS operations
- Separation of concerns: core DNS logic, output formatting, CLI interface
- Configuration via YAML/JSON or environment variables

### Testing Strategy
- Unit tests for all core DNS query functions
- Integration tests for CLI commands
- Coverage target: 90%+
- pytest-asyncio for async test support
- Fixtures for mocking DNS servers

### Git Workflow
- **Branching**: GitHub Flow (main branch + feature branches)
- **Commits**: Conventional commits (feat/, fix/, chore/, docs/)
- **PRs**: Required for merging to main
- **Releases**: Semantic versioning with GitHub releases

## Domain Context
DNS protocol specifics, common record types (A, AAAA, MX, TXT, NS, CNAME), and async I/O patterns for network operations.

## Important Constraints
- Must handle DNS timeouts gracefully
- Support for common DNS server configurations
- Cross-platform compatibility (Linux, macOS, Windows)

## External Dependencies
- DNS resolution libraries (dnspython or equivalent)
- Network I/O utilities
- Async runtime (asyncio)
