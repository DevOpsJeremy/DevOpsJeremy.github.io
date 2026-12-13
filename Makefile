.PHONY: docs

ZENSICAL_BUILD_ARGS ?= --clean
docs: pre-docs
	zensical build $(ZENSICAL_BUILD_ARGS)

RESIZE_IMAGES_SCRIPT ?= ./hooks/resize_images.py
RESIZE_IMAGES_ARGS ?=
resize-images:
	python $(RESIZE_IMAGES_SCRIPT) $(RESIZE_IMAGES_ARGS)
pre-docs: install-deps resize-images

install-deps:
	pip install .

# Include leading slash for paths relative to cwd
TRASH ?= site /docs/other/Photography/images-resized __pycache__
clean:
	@set -f; \
	for item in $(TRASH); do \
		if [[ $$item == /* ]]; then NAME=".$$item"; else NAME=".*/$${item}"; fi ; \
		find . -wholename "$$NAME" -exec rm -vrf {} + 2>/dev/null || true; \
	done
