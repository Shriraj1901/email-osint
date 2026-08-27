"""
Command-line interface.

Usage:
    python -m email_osint.cli someone@example.com
"""

import argparse
import sys

from .runner import run_checks_sync
from .base import Status
from .modules import ALL_MODULES


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="email-osint",
        description="Check which services an email address is registered on.",
    )
    parser.add_argument("email", help="Target email address")
    parser.add_argument(
        "--only-found",
        action="store_true",
        help="Only print services where the email was FOUND",
    )
    args = parser.parse_args()

    print(f"Checking {args.email} across {len(ALL_MODULES)} services ...\n")
    results = run_checks_sync(args.email)

    # FOUND first, then NOT_FOUND, then UNKNOWN/ERROR — easiest to scan
    order = {Status.FOUND: 0, Status.NOT_FOUND: 1, Status.UNKNOWN: 2, Status.ERROR: 3}
    results.sort(key=lambda r: order[r.status])

    for result in results:
        if args.only_found and result.status != Status.FOUND:
            continue
        print(result)

    found_count = sum(1 for r in results if r.status == Status.FOUND)
    print(f"\n{found_count}/{len(results)} services returned FOUND")


if __name__ == "__main__":
    sys.exit(main())
