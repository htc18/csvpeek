"""Command line interface for csvpeek."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .cleaner import clean_rows, format_table, read_csv, write_csv


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="csvpeek",
        description="Preview and clean CSV files without opening a spreadsheet.",
    )
    parser.add_argument("file", help="path to the CSV file")
    parser.add_argument("-n", "--rows", type=int, default=10, help="number of rows to preview (default: 10)")
    parser.add_argument("-d", "--delimiter", default=",", help="field delimiter (default: comma)")
    parser.add_argument("--clean", action="store_true", help="normalise headers and drop blank/duplicate rows")
    parser.add_argument("-o", "--out", help="write the cleaned rows to this CSV file")
    parser.add_argument("--version", action="version", version="%(prog)s " + __version__)
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        rows = read_csv(args.file, delimiter=args.delimiter)
    except OSError as exc:
        print("csvpeek: cannot read %s: %s" % (args.file, exc), file=sys.stderr)
        return 1

    if args.clean:
        rows = clean_rows(rows)

    if args.out:
        write_csv(args.out, rows, delimiter=args.delimiter)
        print("wrote %d rows to %s" % (len(rows), args.out))
        return 0

    preview = rows[: max(args.rows, 1) + (1 if args.clean else 0)]
    print(format_table(preview))
    if len(rows) > len(preview):
        print("... %d more rows" % (len(rows) - len(preview)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
