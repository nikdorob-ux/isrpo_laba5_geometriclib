import unittest
from figures.triangle import area, perimeter


class TestTriangle(unittest.TestCase):

        def test_area(self):
                self.assertAlmostEqual(area(4, 5), 10)

        def test_area_zero_five(self):
                self.assertAlmostEqual(area(0, 5), 0)

        def test_area_zero_height(self):
                self.assertAlmostEqual(area(4, 0), 0)

        def test_area_float_int(self):
                self.assertAlmostEqual(area(2.5, 4), 5)

        def test_area_negative_side(self):
                with self.assertRaises(ValueError):
                        area(-5, 10)

        def test_area_negative_height(self):
                with self.assertRaises(ValueError):
                        area(5, -10)

        def test_area_string_side(self):
                with self.assertRaises(TypeError):
                        area("4", 5)


        def test_perimeter(self):
                self.assertAlmostEqual(perimeter(3, 4, 5), 12)

        def test_perimeter_equal_sides(self):
                self.assertAlmostEqual(perimeter(5, 5, 5), 15)

        def test_perimeter_zero(self):
                self.assertAlmostEqual(perimeter(0, 0, 0), 0)

        def test_perimeter_float(self):
                self.assertAlmostEqual(perimeter(1.5, 2.5, 3), 7)

        def test_perimeter_negative_side(self):
                with self.assertRaises(ValueError):
                        perimeter(-3, 4, 5)

        def test_perimeter_string_side(self):
                with self.assertRaises(TypeError):
                        perimeter("3", 4, 5)
