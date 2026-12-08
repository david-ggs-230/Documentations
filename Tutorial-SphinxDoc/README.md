# Sphinx Documentation Tutorial

A practical guide for building technical documentation with **Sphinx**, using reStructuredText (`*.rst`).

This repo contains ready-to-use examples, workflow notes, configuration snippets and troubleshooting for building maintainable technical handbooks.

## What is covered
- Sphinx project initialization (`sphinx-quickstart`)
- `conf.py` basic configuration
- reStructuredText syntax: headings, code blocks, tables, notes
- Build HTML / other output formats
- Local preview workflow
- `.gitignore` setup for Sphinx (ignore `build/`)
- Organize multi-topic documentation repositories
- Integrate with Git: push docs to GitHub / private server
- Common build errors and fixes
- Structure tips for engineering tutorials (Linux, Git, Web3, React, Spring Boot etc.)

## Project structure example
```
.
├── source/
│   ├── index.rst
│   ├── git/
│   ├── linux/
│   └── ...
├── build/              # Ignored by git
├── make.bat
└── Makefile
```
## Quick start
```bash
# Install sphinx
pip install sphinx

# Build html
make html

# Open output
open build/html/index.html
