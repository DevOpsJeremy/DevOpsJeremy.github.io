from pathlib import Path
from itertools import chain
from PIL import Image
import hashlib
import logging
import argparse
from os import makedirs
from os.path import relpath, join

log: logging.Logger = logging.getLogger(__name__)


def get_file_hash(filepath):
	"""Generate MD5 hash of a file."""
	with open(filepath, "rb") as f:
		bytes = f.read()
		readable_hash = hashlib.md5(bytes).hexdigest()
	return readable_hash


def get_existing_hashes(hash_file_path):
	"""Read existing hashes from cache file."""
	hash_file_path = Path(hash_file_path)
	if hash_file_path.exists():
		with open(hash_file_path, 'r') as file:
			return file.read().splitlines()
	return []


def write_hashes(hashes, hash_file_path):
	"""Write hashes to cache file."""
	hash_file_path = Path(hash_file_path)
	with open(hash_file_path, 'w') as file:
		for hash in hashes:
			file.write(f'{hash}\n')


def resize_image(file, target_dir, size):
	"""Resize image to specified dimensions and save to target directory."""
	try:
		with Image.open(file) as img:
			tuple_size = tuple(size)
			img.thumbnail(tuple_size)
			base_filename = file.name
			img.save(target_dir / base_filename)
	except Exception as e:
		log.error(f'Error resizing image {file}: {e}')


def process_images(docs_dir, site_dir, source_dir_name, target_dir_name, size, 
                   extensions, enable_cache=True, debug=False):
	"""Process and resize images in source directories."""
	base_dir = Path(docs_dir)
	for source_dir in base_dir.rglob(source_dir_name):
		content_changed = False
        #target_dir = source_dir.parent / target_dir_name
		target_dir = Path(site_dir) / (source_dir.parent.relative_to(base_dir) / target_dir_name)
		target_dir.mkdir(exist_ok=True, parents=True)

		hash_file_path = source_dir / '.resize-hash'
		existing_hashes = get_existing_hashes(hash_file_path)

		for ext in extensions:
			for file in chain(source_dir.glob(f'*{ext.lower()}'), source_dir.glob(f'*{ext.upper()}')):
				file_hash = get_file_hash(file)
				if not enable_cache or not (target_dir / file.name).exists() or file_hash not in existing_hashes:
					content_changed = True
					resize_image(file, target_dir, size)
					if debug:
						log.info(f'Resized image {file} to {target_dir}')
					existing_hashes.append(file_hash)

		if content_changed:
			write_hashes(existing_hashes, hash_file_path)

	log.info(f'Resized images from `{source_dir_name}` to `{target_dir_name}` with size {size}')


def main():
	"""Command-line interface for image resizing."""
	parser = argparse.ArgumentParser(description='Resize images in documentation')
	parser.add_argument('--docs-dir', type=Path, default=Path('docs'), help='Path to documentation source directory (default: %(default)s)')
	parser.add_argument('--site-dir', type=Path, default=Path('site'), help='Path to documentation build output directory (default: %(default)s)')
	parser.add_argument('--source-dir', help='Source subdirectory containing large images, relative to --docs-dir')
	parser.add_argument('--target-dir', help='Target subdirectory for resized images, relative to --source-dir')
	parser.add_argument('--size', nargs=2, type=int, default=[350, 350], 
	                    help='Target image dimensions: width height (default: %(default)s)')
	parser.add_argument('--extensions', nargs='+', 
	                    default=['.jpg', '.jpeg', '.png', '.gif', '.svg'],
	                    help='Image file extensions to process (default: %(default)s)')
	parser.add_argument('--no-cache', action='store_true', 
	                    help='Disable caching (process all images regardless of hash)')
	parser.add_argument('--debug', action='store_true', 
	                    help='Enable debug logging')

	args = parser.parse_args()

	if args.debug:
		logging.basicConfig(level=logging.DEBUG)
	else:
		logging.basicConfig(level=logging.INFO)

	process_images(
		docs_dir=args.docs_dir,
		site_dir=args.site_dir,
		source_dir_name=args.source_dir,
		target_dir_name=args.target_dir,
		size=args.size,
		extensions=args.extensions,
		enable_cache=not args.no_cache,
		debug=args.debug
	)


if __name__ == '__main__':
	main()
