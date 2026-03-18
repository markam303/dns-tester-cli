# Contributing to DNS Tester

Thank you for your interest in contributing!

## Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/dns-tester
cd dns-tester

# Install dependencies
uv sync

# Install dev dependencies
uv sync --extra dev
```

## Code Quality

We use standard Python tooling:

```bash
# Format code
uv run black src/ tests/

# Sort imports
uv run isort src/ tests/

# Lint
uv run ruff check src/ tests/
```

## Testing

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=dns_tester --cov-report=term-missing
```

## Commit Messages

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

## Pull Requests

1. Create a feature branch from `main`
2. Make your changes
3. Ensure code is formatted and tests pass
4. Submit a pull request with a clear description

## Reporting Issues

Please report bugs and feature requests via GitHub Issues. Include:
- Python version
- OS
- Steps to reproduce
- Expected vs actual behavior
