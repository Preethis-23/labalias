"""Command line: ``labalias NAME [VALUE] [UNIT]`` prints the result as JSON."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from . import LOINC_NOTICE, __version__
from .core import list_markers, normalize


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="labalias",
        description="Map a lab test name as printed on a report to a LOINC code and one unit.",
        epilog="Not a medical device. No clinical advice. " + LOINC_NOTICE,
    )
    parser.add_argument("name", nargs="?", help='test name, e.g. "S. Creatinine"')
    parser.add_argument("value", nargs="?", help="result value, e.g. 1.1")
    parser.add_argument("unit", nargs="?", help='unit as printed, e.g. "mg/dL"')
    parser.add_argument("--list", action="store_true", help="print the marker table and exit")
    parser.add_argument("--notice", action="store_true", help="print the LOINC notice and exit")
    parser.add_argument("--version", action="version", version=f"labalias {__version__}")
    args = parser.parse_args(argv)

    if args.notice:
        print(LOINC_NOTICE)
        return 0
    if args.list:
        print(json.dumps(list_markers(), indent=2, ensure_ascii=False))
        return 0
    if not args.name:
        parser.print_usage(sys.stderr)
        return 2

    result = normalize(args.name, args.value, args.unit)
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
    return 1 if result.needs_review else 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
