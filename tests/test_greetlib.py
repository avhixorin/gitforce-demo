from greetlib import greet, title_case


def test_greet():
    assert greet("World") == "Hello, World!"


def test_title_case_normal_input():
    assert title_case("hello world") == "Hello World"


def test_title_case_mixed_case_input():
    assert title_case("hELLO wORLD") == "Hello World"


def test_title_case_multiple_whitespace():
    assert title_case("  hello\t\nworld  ") == "Hello World"


def test_title_case_empty_input():
    assert title_case("") == ""


def test_title_case_whitespace_only_input():
    assert title_case(" \t\n ") == ""
