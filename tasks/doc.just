# run doc tasks
[group('doc')]
doc: doc-build

# build the documentation
[group('doc')]
doc-build: clean-docs
    uv run pdoc --docformat="google" --output-directory=docs {{SOURCES}}/{{PACKAGE}}

# serve the documentation
[group('doc')]
doc-serve port="8088":
    uv run pdoc --docformat="google" --port={{port}} {{SOURCES}}/{{PACKAGE}}
