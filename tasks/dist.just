# run dist tasks
[group('dist')]
dist: dist-build

# build python package
[group('package')]
dist-build: clean-dist
	uv build
