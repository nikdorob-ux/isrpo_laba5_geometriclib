import unittest
from figures.rectangle import area, perimeter

class TestRectangle(unittest.TestCase):

        def test_area_10_5(self):
                self.assertAlmostEqual(area(10, 5), 50)

        def test_area_0_100(self):
                self.assertAlmostEqual(area(0, 100), 0)

        def test_area_1_2(self):
                self.assertAlmostEqual(area(1, 2), 2)

        def test_area_zero_zero(self):
                self.assertAlmostEqual(area(0, 0), 0)

        def test_area_negative_side(self):
                with self.assertRaises(ValueError):
                        area(-5, 10)

        def test_area_string_side(self):
                with self.assertRaises(TypeError):
                        area("10", 5)


        def test_perimeter_10_10(self):
                self.assertAlmostEqual(perimeter(10, 10), 40)

        def test_perimeter_zero_zero(self):
                self.assertAlmostEqual(perimeter(0, 0), 0)

        def test_perimeter_0_10(self):
                self.assertAlmostEqual(perimeter(0, 10), 20)

        def test_perimeter_1_2(self):
                self.assertAlmostEqual(perimeter(1, 2), 6)

        def test_perimeter_negative_side(self):
                with self.assertRaises(ValueError):
                        area(-5, 10)

        def test_perimeter_string_side(self):
                with self.assertRaises(TypeError):
                        perimeter("10", 5)

