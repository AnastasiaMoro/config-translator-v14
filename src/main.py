"""Main entry point for the configuration translator CLI."""

import argparse
import sys
from .parser import parse_config
from .xml_builder import generate_xml


def create_parser() -> argparse.ArgumentParser:
    """Creates and configures CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Config language to XML translator (Variant 14)"
    )
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Path to the input config file"
    )
    return parser


def read_input_file(file_path: str) -> str:
    """Reads text from the specified input file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Executes the main translation pipeline."""
    cli_parser = create_parser()
    args = cli_parser.parse_args()
    text = read_input_file(args.input)
    try:
        ast = parse_config(text)
        xml_output = generate_xml(ast)
        print(xml_output)
    except SyntaxError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()