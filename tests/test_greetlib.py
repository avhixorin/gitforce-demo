from greetlib import count_words, farewell, greet


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_greet_excited():
    assert greet("World", excited=True) == "HELLO, WORLD!"


def test_farewell():
    assert farewell("World") == "Goodbye, World."


def test_count_words_normal():
    assert count_words("hello world foo") == 3


def test_count_words_empty():
    assert count_words("") == 0


def test_count_words_extra_whitespace():
    assert count_words("  hello    world  ") == 2