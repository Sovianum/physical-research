"""Command-line entrypoint for the ERA5 heatwave robustness project."""

from __future__ import annotations

import argparse
import sys

from .config import ConfigValidationError, validate_config_bundle


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="era5_heatwave_robustness",
        description="ERA5 heatwave robustness research utilities.",
    )
    subparsers = parser.add_subparsers(dest="command")

    validate_parser = subparsers.add_parser(
        "validate-config",
        help="Validate committed config files without running scientific processing.",
    )
    validate_parser.add_argument(
        "--config-dir",
        default=None,
        help="Directory containing the PR2 TOML config files. Defaults to ./configs.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "validate-config":
        try:
            summary = validate_config_bundle(args.config_dir)
        except ConfigValidationError as exc:
            print(exc, file=sys.stderr)
            return 1
        print(summary.to_text())
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
