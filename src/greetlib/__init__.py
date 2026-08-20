"""greetlib — a tiny greeting library."""

from __future__ import annotations


def greet(name: str, *, excited: bool = False) -> str:
    """Return a friendly greeting for ``name``.

    >>> greet("World")
    'Hello, World!'
    """
    base = f"Hello, {name}!"
    return base.upper() if excited else base


def farewell(name: str) -> str:
    """Return a farewell for ``name``.

    >>> farewell("World")
    'Goodbye, World.'
    """
    return f"Goodbye, {name}."


def count_words(text: str) -> int:
    """Return the number of words in ``text`` (split on whitespace)."""
    return len(text.split())