"""Module for converting AST to XML format."""

import xml.etree.ElementTree as ET
from typing import Any, Dict, List

INDENT_SPACES = 2


def _build_from_dict(data: Dict[str, Any]) -> ET.Element:
    """Builds XML element based on dictionary type."""
    node_type = data.get("type")
    if node_type == "var":
        return _build_var_element(data)
    if node_type == "array":
        return _build_array_element(data)
    if node_type == "number":
        return _build_number_element(data)
    if node_type == "string":
        return _build_string_element(data)
    return ET.Element("unknown")


def _build_number_element(data: Dict[str, Any]) -> ET.Element:
    """Builds XML element for a number."""
    elem = ET.Element("number")
    elem.text = str(data["value"])
    return elem


def _build_string_element(data: Dict[str, Any]) -> ET.Element:
    """Builds XML element for a string."""
    elem = ET.Element("string")
    elem.text = data["value"]
    return elem


def _build_var_element(data: Dict[str, Any]) -> ET.Element:
    """Builds XML element for variable declaration."""
    elem = ET.Element("var", attrib={"name": data["name"]})
    elem.append(_build_from_dict(data["value"]))
    return elem


def _build_array_element(data: Dict[str, Any]) -> ET.Element:
    """Builds XML element for array."""
    elem = ET.Element("array")
    for item in data["items"]:
        elem.append(_build_from_dict(item))
    return elem


def _build_element(data: Any) -> ET.Element:
    """Dispatches element construction by node kind."""
    if isinstance(data, dict):
        return _build_from_dict(data)
    return ET.Element("unknown")


def generate_xml(ast: List[Dict[str, Any]]) -> str:
    """Generates formatted XML string from AST."""
    root = ET.Element("config")
    for node in ast:
        root.append(_build_element(node))
    ET.indent(root, space=" " * INDENT_SPACES)
    return ET.tostring(root, encoding="unicode")