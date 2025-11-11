# Agents

This file provides instructions for coding agents using the [AGENTS.md](https://agents.md/) format.

## Principles

- **Keep it Simple (KISS)**: Do not over-engineer. Favor clarity and simplicity over complexity.
- **Use Modern Python**: Adhere to the latest tools and standards as defined in `pyproject.toml`.

## Guidelines

- **Run Local Checks**: Before committing, always run `just check` to ensure all quality gates pass.
- **Follow the Tooling**: Use the project tools. Do not introduce new tools without a justification.
- **Share Your Progress**: Use `TASKS.md` to keep track of your progress. Treat it like a TODO list.

## Environment

- **Programming Language**: Python 3.13
- **Package Manager**: `uv`. Execute commands with `uv run ...`
- **Task Runner**: `just` for automating project commands. See `justfile` for available tasks.

## Best Practices

- **Online Documentation**: Always verify with the latest online documentation before implementing new features.

## Project Specifics

- **Testing**: Use a real test instance of Gemini Enterprise for unit tests. Avoid mock-ups for API interactions.
