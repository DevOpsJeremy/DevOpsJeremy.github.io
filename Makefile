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

TRASH_FILES ?= site docs/other/Photography/images-resized __pycache__
clean:
	@for item in $(TRASH_FILES); do \
		if [ -e "$$item" ]; then \
			rm -vrf "$$item"; \
		else \
			find . -name "$$item" -exec rm -vrf {} + 2>/dev/null || true; \
		fi \
	done
