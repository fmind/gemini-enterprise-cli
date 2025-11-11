# run check tasks
[group('check')]
check: check-lock check-code check-type check-format check-coverage

# check code quality
[group('check')]
check-code:
    uv run ruff check {{SOURCES}} {{TESTS}}

# check code coverage
[group('check')]
check-coverage numprocesses="auto":
    uv run pytest --numprocesses={{numprocesses}} --cov={{SOURCES}} {{TESTS}}

# check code format
[group('check')]
check-format:
    uv run ruff format --check {{SOURCES}} {{TESTS}}

# check code lock
[group('check')]
check-lock:
    uv lock --check

# check unit tests
[group('check')]
check-test numprocesses="auto":
    uv run pytest --numprocesses={{numprocesses}} {{TESTS}}

# check code typing
[group('check')]
check-type:
    uv run ty check {{SOURCES}} {{TESTS}}
