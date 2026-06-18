"""CLI command definitions."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Build the top-level argument parser."""
    parser = argparse.ArgumentParser(prog="lms-cli", description="LMS command-line interface")
    parser.add_argument("--version", action="store_true", help="Show the installed version")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    from lms_cli import __version__

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.version:
        print(__version__)
        return 0

    parser.print_help()
    return 0
