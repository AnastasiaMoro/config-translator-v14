"""Module for storing the Lark grammar of the config language."""

CONFIG_GRAMMAR = r"""
    start: statement*
    statement: var_decl | value
    var_decl: "var" NAME value ";"
    value: NUMBER | STRING | array | const_eval

    array: "#(" value* ")"
    const_eval: "@{" NAME "}"

    NUMBER: /[+-]?([1-9][0-9]*|0)/
    STRING: /"[^"]*"/
    NAME: /[a-zA-Z][_a-zA-Z0-9]*/

    %ignore /\s+/
"""