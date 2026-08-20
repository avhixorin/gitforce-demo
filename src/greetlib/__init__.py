"""Greeting utilities."""


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def title_case(text: str) -> str:
    """Capitalize each whitespace-separated word and normalize spacing."""
    return " ".join(word[0].upper() + word[1:].lower() for word in text.split())
