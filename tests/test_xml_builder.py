"""Tests for the XML builder module (Variant 14)."""

from src.xml_builder import generate_xml


def test_xml_number():
    """Tests XML generation for a number node."""
    ast = [{"type": "number", "value": 42}]
    xml = generate_xml(ast)
    assert "<number>42</number>" in xml


def test_xml_string():
    """Tests XML generation for a string node."""
    ast = [{"type": "string", "value": "hello"}]
    xml = generate_xml(ast)
    assert "<string>hello</string>" in xml


def test_xml_var():
    """Tests XML generation for a var node."""
    ast = [{
        "type": "var",
        "name": "x",
        "value": {"type": "number", "value": 5}
    }]
    xml = generate_xml(ast)
    assert 'name="x"' in xml
    assert "<number>5</number>" in xml


def test_xml_array():
    """Tests XML generation for an array node."""
    ast = [{
        "type": "array",
        "items": [
            {"type": "number", "value": 1},
            {"type": "number", "value": 2}
        ]
    }]
    xml = generate_xml(ast)
    assert "<array>" in xml
    assert xml.count("<number>") == 2


def test_xml_nested_array():
    """Tests XML generation for a nested array."""
    inner = {
        "type": "array",
        "items": [{"type": "number", "value": 9}]
    }
    ast = [{"type": "array", "items": [inner]}]
    xml = generate_xml(ast)
    assert xml.count("<array>") == 2