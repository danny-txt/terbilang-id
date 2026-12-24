"""Indonesian number-to-words (terbilang) and rupiah formatting.

Invoices and receipts in Indonesia print the amount in words next to
the digits (``Rp1.500.000`` / "satu juta lima ratus ribu rupiah").
Getting "seribu" vs "satu ribu" and "sebelas" right by hand is exactly
the kind of thing that should be a library call.
"""

from __future__ import annotations

_UNITS = [
    "",
    "satu",
    "dua",
    "tiga",
    "empat",
    "lima",
    "enam",
    "tujuh",
    "delapan",
    "sembilan",
    "sepuluh",
    "sebelas",
]
_SCALES = ["", "ribu", "juta", "miliar", "triliun", "kuadriliun"]


def _below_thousand(n: int) -> str:
    words: list[str] = []
    hundreds, rest = divmod(n, 100)
    if hundreds == 1:
        words.append("seratus")
    elif hundreds:
        words.append(f"{_UNITS[hundreds]} ratus")
    if rest:
        if rest < 12:
            words.append(_UNITS[rest])
        elif rest < 20:
            words.append(f"{_UNITS[rest - 10]} belas")
        else:
            tens, unit = divmod(rest, 10)
            words.append(f"{_UNITS[tens]} puluh")
            if unit:
                words.append(_UNITS[unit])
    return " ".join(words)


def terbilang(number: int) -> str:
    """Return ``number`` spelled out in Indonesian.

    >>> terbilang(1500000)
    'satu juta lima ratus ribu'
    >>> terbilang(1000)
    'seribu'
    >>> terbilang(0)
    'nol'
    """
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("terbilang expects an int")
    if number == 0:
        return "nol"
    if number < 0:
        return "minus " + terbilang(-number)
    if number >= 1000 ** len(_SCALES):
        raise ValueError("number too large")
    groups: list[str] = []
    scale = 0
    while number:
        number, group = divmod(number, 1000)
        if group:
            if scale == 1 and group == 1:
                groups.append("seribu")
            elif scale == 0:
                groups.append(_below_thousand(group))
            else:
                groups.append(f"{_below_thousand(group)} {_SCALES[scale]}")
        scale += 1
    return " ".join(reversed(groups))


def format_rupiah(amount: int, *, with_rp: bool = True) -> str:
    """Format an integer amount the Indonesian way: ``Rp1.500.000``."""
    sign = "-" if amount < 0 else ""
    digits = f"{abs(amount):,}".replace(",", ".")
    return f"{sign}{'Rp' if with_rp else ''}{digits}"


def parse_rupiah(text: str) -> int:
    """Parse ``Rp1.500.000``, ``1.500.000`` or ``1500000`` into an int."""
    cleaned = text.strip().removeprefix("Rp").strip().replace(".", "").replace(" ", "")
    if cleaned.endswith(",00"):
        cleaned = cleaned[:-3]
    if not cleaned.lstrip("-").isdigit():
        raise ValueError(f"cannot parse rupiah amount: {text!r}")
    return int(cleaned)


def invoice_line(amount: int) -> str:
    """``Rp1.500.000 (satu juta lima ratus ribu rupiah)``"""
    return f"{format_rupiah(amount)} ({terbilang(amount)} rupiah)"
