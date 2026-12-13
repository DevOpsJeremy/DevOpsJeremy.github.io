.PHONY: docs

docs: pre-docs build-docs post-docs

ZENSICAL_BUILD_ARGS ?= --clean
build-docs:
	zensical build $(ZENSICAL_BUILD_ARGS)

RESIZE_IMAGES_SCRIPT ?= ./hooks/resize_images.py
RESIZE_IMAGES_ARGS ?= --source-dir other/Photography/images --target-dir images-resized
resize-images:
	python $(RESIZE_IMAGES_SCRIPT) $(RESIZE_IMAGES_ARGS)

post-docs: resize-images
pre-docs: install-deps

install-deps:
	pip install .

# Include leading slash for paths relative to cwd
TRASH ?= site /docs/other/Photography/images-resized __pycache__
clean:
	@set -f; \
	for item in $(TRASH); do \
		if [[ $$item == /* ]]; then NAME=".$$item"; else NAME=".*/$${item}"; fi ; \
		find . -wholename "$$NAME" -exec rm -vrf {} + ; \
	done
