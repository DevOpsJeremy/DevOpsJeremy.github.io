.PHONY: docs

ZENSICAL_BUILD_ARGS ?= --clean
docs:
	zensical build $(ZENSICAL_BUILD_ARGS)
