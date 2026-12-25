"""Single source of truth for the ShellHunt version.

Kept in its own module so packaging tools can read it statically
(``pyproject.toml`` dynamic version) without importing the package or
the top-level ``shellhunt.py`` launcher script.
"""

__version__ = "3.3.0"
