# Makefile — Jess Keeler Portfolio Automation
PYTHON = python3

.PHONY: all build watch import blog-import new-post list remove remove-blog

all: build

# Compile all src/*.md, src/*.html, src/blog/*.md, and assets/art/* into static HTML
build:
	$(PYTHON) build.py

# Automatically rebuild whenever a file in src/, assets/art/, or template.html is saved
watch:
	$(PYTHON) build.py --watch

# Batch-convert all .docx / .pdf / .ditamap files inside ./docx_inbox/ into Writing Samples
import:
	$(PYTHON) import_docx.py --inbox

# Batch-convert all .docx files inside ./blog_inbox/ into Blog Posts
blog-import:
	$(PYTHON) import_docx.py --blog-inbox

# Create a new Markdown blog post: make new-post TITLE="My Post Title"
new-post:
	@if [ -z "$(TITLE)" ]; then echo "Usage: make new-post TITLE=\"My Post Title\""; exit 1; fi
	$(PYTHON) build.py --new-post "$(TITLE)"

# List all current writing sample slugs
list:
	$(PYTHON) import_docx.py --list

# Remove a writing sample completely: make remove SLUG=sample-name
remove:
	@if [ -z "$(SLUG)" ]; then echo "Usage: make remove SLUG=<sample-slug>"; exit 1; fi
	$(PYTHON) import_docx.py --remove "$(SLUG)"

# Remove a blog post completely: make remove-blog SLUG=2026-11-12-post-name
remove-blog:
	@if [ -z "$(SLUG)" ]; then echo "Usage: make remove-blog SLUG=<blog-slug>"; exit 1; fi
	$(PYTHON) import_docx.py --remove-blog "$(SLUG)"
