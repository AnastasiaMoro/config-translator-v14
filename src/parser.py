"""Module for parsing config text into an AST."""

from typing import Any, Dict, List
from lark import Lark, Transformer, UnexpectedInput
from lark.exceptions import VisitError
from .grammar import CONFIG_GRAMMAR


class ConfigTransformer(Transformer):
    """Transforms Lark parse tree into Python dicts."""

    def __init__(self) -> None:
        """Initializes the transformer with empty context."""
        self.context: Dict[str, Any] = {}

    def start(self, items: List[Any]) -> List[Dict[str, Any]]:
        """Returns the list of top-level statements."""
        return list(items)

    def statement(self, items: List[Any]) -> Any:
        """Passes through the single child of statement rule."""
        return items[0]

    def value(self, items: List[Any]) -> Any:
        """Passes through the single child of value rule."""
        return items[0]

    def var_decl(self, items: List[Any]) -> Dict[str, Any]:
        """Processes variable declaration and saves it."""
        name = str(items[0])
        value = items[1]
        self.context[name] = value
        return {"type": "var", "name": name, "value": value}

    def const_eval(self, items: List[Any]) -> Any:
        """Evaluates constant reference from context."""
        name = str(items[0])
        if name not in self.context:
            raise ValueError(f"Undefined constant: {name}")
        return self.context[name]

    def array(self, items: List[Any]) -> Dict[str, Any]:
        """Processes array construction."""
        return {"type": "array", "items": list(items)}

    def NUMBER(self, token: Any) -> Dict[str, Any]:
        """Processes numeric literal."""
        return {"type": "number", "value": int(token)}

    def STRING(self, token: Any) -> Dict[str, Any]:
        """Processes string literal without quotes."""
        raw = str(token)
        return {"type": "string", "value": raw[1:-1]}

    def NAME(self, token: Any) -> str:
        """Returns identifier name."""
        return str(token)


def parse_config(text: str) -> List[Dict[str, Any]]:
    """Parses config text and returns a list of AST nodes."""
    parser = Lark(CONFIG_GRAMMAR, parser="lalr")
    try:
        tree = parser.parse(text)
    except UnexpectedInput as exc:
        raise SyntaxError(f"Syntax error: {exc}") from exc
    transformer = ConfigTransformer()
    try:
        result = transformer.transform(tree)
    except VisitError as exc:
        raise ValueError(str(exc.orig_exc)) from exc.orig_exc
    return result
