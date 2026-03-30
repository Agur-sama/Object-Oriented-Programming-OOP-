import unittest
from season import season

class TestSeasonFunction(unittest.TestCase):
    def test_winter(self):
        self.assertEqual(season(12), "Winter")
        self.assertEqual(season(1), "Winter")
        self.assertEqual(season(2), "Winter")

    def test_spring(self):
        self.assertEqual(season(3), "Spring")
        self.assertEqual(season(4), "Spring")
        self.assertEqual(season(5), "Spring")

    def test_summer(self):
        self.assertEqual(season(6), "Summer")
        self.assertEqual(season(7), "Summer")
        self.assertEqual(season(8), "Summer")

    def test_autumn(self):
        self.assertEqual(season(9), "Autumn")
        self.assertEqual(season(10), "Autumn")
        self.assertEqual(season(11), "Autumn")

    def test_invalid_month_low(self):
        with self.assertRaises(ValueError):
            season(0)

    def test_invalid_month_high(self):
        with self.assertRaises(ValueError):
            season(13)

    def test_non_integer_input(self):
        with self.assertRaises(TypeError):
            season("March")
        with self.assertRaises(TypeError):
            season(5.5)

if __name__ == "__main__":
    unittest.main(verbosity=2)
