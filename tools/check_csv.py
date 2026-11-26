#!/usr/bin/env python3
"""Check a CSV's header and row widths before importing it."""

import argparse
from collections import Counter
import csv
from pathlib import Path
import sys


def check_csv(path, delimiter):
    """Return the data row count and number of structural issues."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter=delimiter, strict=True)
        try:
            header = next(reader, [])
            if not header:
                print("Line 1: missing header.", file=sys.stderr)
                return 0, 1

            names = [name.strip() for name in header]
            issues = 0
            for column, name in enumerate(names, start=1):
                if not name:
                    print(f"Line 1: blank header in column {column}.", file=sys.stderr)
                    issues += 1
            for name, count in Counter(names).items():
                if name and count > 1:
                    print(f"Line 1: duplicate header {name!r}.", file=sys.stderr)
                    issues += 1

            records = 0
            while True:
                start_line = reader.line_num + 1
                row = next(reader, None)
                if row is None:
                    break
                if not row:
                    continue
                records += 1
                if len(row) != len(header):
                    print(
                        f"Line {start_line}: expected {len(header)} fields, found {len(row)}.",
                        file=sys.stderr,
                    )
                    issues += 1

            return records, issues
        except csv.Error as error:
            raise ValueError(f"Line {reader.line_num}: {error}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 CSV file with a header")
    parser.add_argument("--delimiter", default=",", help=r"field separator (use \t for tab)")
    args = parser.parse_args()
    delimiter = "\t" if args.delimiter == r"\t" else args.delimiter
    if len(delimiter) != 1 or delimiter in '\r\n"':
        parser.error("delimiter must be one character other than a newline or double quote")

    try:
        records, issues = check_csv(args.path, delimiter)
    except (OSError, ValueError) as error:
        print(f"{args.path}: {error}", file=sys.stderr)
        return 2

    print(f"Checked {records} data rows. Found {issues} structural issues.")
    return int(issues > 0)


if __name__ == "__main__":
    sys.exit(main())
