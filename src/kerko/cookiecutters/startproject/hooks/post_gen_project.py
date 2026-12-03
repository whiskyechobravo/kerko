#!/usr/bin/env python
"""Post-generation hooks for the startproject cookiecutter."""

from pathlib import Path

Path("dotenv").rename(".env")
Path("dotflaskenv").rename(".flaskenv")
Path("dotgitignore").rename(".gitignore")
Path("dotsecrets.toml").rename(".secrets.toml")
