import unittest

from terbilang_id.core import format_rupiah, invoice_line, parse_rupiah, terbilang


class TerbilangTest(unittest.TestCase):
    def test_units_and_teens(self):
        self.assertEqual(terbilang(0), "nol")
        self.assertEqual(terbilang(11), "sebelas")
        self.assertEqual(terbilang(19), "sembilan belas")
        self.assertEqual(terbilang(42), "empat puluh dua")

    def test_hundreds(self):
        self.assertEqual(terbilang(100), "seratus")
        self.assertEqual(terbilang(115), "seratus lima belas")
        self.assertEqual(terbilang(999), "sembilan ratus sembilan puluh sembilan")

    def test_scales(self):
        self.assertEqual(terbilang(1000), "seribu")
        self.assertEqual(terbilang(1100), "seribu seratus")
        self.assertEqual(terbilang(1_500_000), "satu juta lima ratus ribu")
        self.assertEqual(terbilang(2_000_000_000), "dua miliar")
        self.assertEqual(terbilang(-5), "minus lima")

    def test_rejects_non_int(self):
        with self.assertRaises(TypeError):
            terbilang(1.5)  # type: ignore[arg-type]

    def test_rupiah_round_trip(self):
        self.assertEqual(format_rupiah(1_500_000), "Rp1.500.000")
        self.assertEqual(parse_rupiah("Rp1.500.000"), 1_500_000)
        self.assertEqual(parse_rupiah("1500000"), 1_500_000)
        with self.assertRaises(ValueError):
            parse_rupiah("banyak")

    def test_invoice_line(self):
        self.assertEqual(
            invoice_line(1500000),
            "Rp1.500.000 (satu juta lima ratus ribu rupiah)",
        )


if __name__ == "__main__":
    unittest.main()
