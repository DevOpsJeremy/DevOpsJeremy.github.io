.PHONY: docs

ZENSICAL_BUILD_ARGS ?= --clean
docs: pre-docs
	zensical build $(ZENSICAL_BUILD_ARGS)

pre-docs: install-deps

install-deps:
	pip install .
