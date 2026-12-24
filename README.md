# terbilang-id

Indonesian number-to-words (*terbilang*) and rupiah formatting.

Invoices and receipts in Indonesia print the amount in words next to
the digits. This library gets "seribu", "sebelas", and "seratus" right
so you do not have to.

## Install

```bash
pip install .
```

## Usage

```bash
terbilang-id 1500000
# satu juta lima ratus ribu
# Rp1.500.000

terbilang-id Rp1.500.000 --invoice
# Rp1.500.000 (satu juta lima ratus ribu rupiah)
```

## Library use

```python
from terbilang_id.core import terbilang, format_rupiah, parse_rupiah, invoice_line

terbilang(1100)          # "seribu seratus"
terbilang(2_000_000_000) # "dua miliar"
format_rupiah(1500000)   # "Rp1.500.000"
parse_rupiah("Rp1.500.000")  # 1500000
invoice_line(1500000)    # "Rp1.500.000 (satu juta lima ratus ribu rupiah)"
```

Supports negative numbers and values up to hundreds of kuadriliun.
No dependencies, Python 3.10+.

## Tests

```bash
python -m unittest discover -s tests -v
```

MIT licensed.
