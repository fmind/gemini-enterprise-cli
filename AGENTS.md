# Agents

This file provides instructions for coding agents using the [AGENTS.md](https://agents.md/) format.

## Principles

- **Keep it Simple (KISS)**: Do not over-engineer. Favor clarity and simplicity over complexity.
- **Use Modern Python**: Adhere to the latest tools and standards as defined in `pyproject.toml`.

## Guidelines

- **Share Your Progress**: Use `TASKS.md` to keep track of your progress and share feedback with the developer.
- **Online Documentation**: Always verify with the latest online documentation before implementing new features.
- **Section Seperation**: In source files, separate the main file sections with `# %%`, like `# %% IMPORTS`.
- **Use new Python syntax**: For instance, use `list | None` instead of `Optional[List]`.
- **Dependency Installation**: Use `uv add` to add new libraries, not `uv pip`. Use the latest version possible.
- **Use Pydantic for classes**: Use Pydantic BaseModel as the base for classes, to benefit from validation.

## Environment

- **Programming Language**: Python 3.13
- **Package Manager**: `uv`. Execute commands with `uv run ...`
- **Task Runner**: `just` for automating project commands. See `justfile` for available tasks.

## Project Specifics

- **Testing**: Use a real test instance of Gemini Enterprise for unit tests. Avoid mock-ups for API interactions.
- **Python Library**: Use the following Python libraries to interact with Gemini Enterprise
  - [google-cloud-discoveryengine](https://cloud.google.com/python/docs/reference/discoveryengine/latest)
- **Online Tutorials**: Use the following online tutorial to see how to use the Python Library
  - <https://docs.cloud.google.com/gemini/enterprise/docs/answer>
- **Project Structure**: This is the current structure for the project:
  - `__init__.py`: Defines the `gemini_enterprise_cli` package.
  - `__main__.py`: Handles command-line argument parsing and application initialization.
  - `settings.py`: Centralizes application settings and configuration management.
  - `services.py`: Implements the core logic for interacting with the Gemini Enterprise API.
  - `interfaces.py`: Defines the user interface for both interactive and direct modes.
- **Default Examples**: The default examples contain information about GCP terms (in documents/).
