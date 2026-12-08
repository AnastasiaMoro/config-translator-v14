"""Tests for the config parser module (Variant 14)."""

import pytest
from src.parser import parse_config


def test_parse_positive_number():
    """Tests parsing of a positive integer."""
    ast = parse_config("42")
    assert ast[0]["type"] == "number"
    assert ast[0]["value"] == 42


def test_parse_negative_number():
    """Tests parsing of a negative integer."""
    ast = parse_config("-7")
    assert ast[0]["type"] == "number"
    assert ast[0]["value"] == -7


def test_parse_zero():
    """Tests parsing of zero."""
    ast = parse_config("0")
    assert ast[0]["value"] == 0


def test_parse_string():
    """Tests parsing of a string literal."""
    ast = parse_config('"hello"')
    assert ast[0]["type"] == "string"
    assert ast[0]["value"] == "hello"


def test_parse_var_and_eval():
    """Tests variable declaration and evaluation."""
    text = 'var x 10; @{x}'
    ast = parse_config(text)
    assert ast[0]["type"] == "var"
    assert ast[1]["type"] == "number"
    assert ast[1]["value"] == 10


def test_parse_array():
    """Tests parsing of an array."""
    ast = parse_config('#( 1 2 3 )')
    assert ast[0]["type"] == "array"
    assert len(ast[0]["items"]) == 3


def test_parse_nested_array():
    """Tests parsing of a nested array."""
    ast = parse_config('#( 1 #( 2 3 ) 4 )')
    assert ast[0]["type"] == "array"
    inner = ast[0]["items"][1]
    assert inner["type"] == "array"


def test_parse_array_of_strings():
    """Tests parsing of an array of strings."""
    ast = parse_config('#( "a" "b" )')
    assert ast[0]["type"] == "array"
    assert ast[0]["items"][0]["value"] == "a"


def test_undefined_constant():
    """Tests error on undefined constant reference."""
    with pytest.raises(ValueError):
        parse_config("@{undefined}")


def test_syntax_error_missing_semicolon():
    """Tests handling of missing semicolon in var."""
    with pytest.raises(SyntaxError):
        parse_config("var x 10")


def test_syntax_error_invalid_token():
    """Tests handling of invalid token."""
    with pytest.raises(SyntaxError):
        parse_config("var x 10; @")