"""Command line interface for terbilang-id."""

from __future__ import annotations

import argparse

from .core import format_rupiah, invoice_line, parse_rupiah, terbilang


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="terbilang-id",
        description="Spell Indonesian numbers and format rupiah amounts.",
    )
    parser.add_argument("amount", help="amount, e.g. 1500000 or Rp1.500.000")
    parser.add_argument(
        "--invoice",
        action="store_true",
        help="print the full invoice line: Rp1.500.000 (satu juta ... rupiah)",
    )
    args = parser.parse_args(argv)
    amount = parse_rupiah(args.amount)
    if args.invoice:
        print(invoice_line(amount))
    else:
        print(terbilang(amount))
        print(format_rupiah(amount))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
