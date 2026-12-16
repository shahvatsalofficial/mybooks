# src/pricewatch/cli.py
import argparse
from pathlib import Path
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pricewatch",
        description="Track product prices and detect target deals.",
    )
    parser.add_argument("--version", action="version", version="pricewatch 0.1.0")
    sub = parser.add_subparsers(dest="command", required=True)

    check_cmd = sub.add_parser("check", help="Check a watchlist file")
    check_cmd.add_argument("watchlist", type=Path, help="Path to watchlist.txt")
    check_cmd.add_argument("--dry-run", action="store_true", help="Skip notifications")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "check":
        if not args.watchlist.exists():
            print(f"Error: file not found: {args.watchlist}", file=sys.stderr)
            return 2
        mode = "DRY-RUN" if args.dry_run else "LIVE"
        print(f"[{mode}] Checking watchlist: {args.watchlist.name}")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main(["check", "watchlist.txt", "--dry-run"]))
