import unittest
from figures.square import area, perimeter

class TestSquare(unittest.TestCase):

        def test_area(self):
                self.assertAlmostEqual(area(5), 25)

        def test_area_zero(self):
                self.assertAlmostEqual(area(0), 0)

        def test_area_one(self):
                self.assertAlmostEqual(area(1), 1)

        def test_area_100(self):
                self.assertAlmostEqual(area(100), 10000)

        def test_area_string_side(self):
                with self.assertRaises(TypeError):
                        area("5")

        def test_area_negative_side(self):
                with self.assertRaises(ValueError):
                        area(-5)


        def test_perimeter_zero(self):
                self.assertAlmostEqual(perimeter(0), 0)

        def test_perimeter(self):
                self.assertAlmostEqual(perimeter(10), 40)

        def test_perimeter_one(self):
                self.assertAlmostEqual(perimeter(1), 4)

        def test_perimeter_radius_5(self):
                self.assertAlmostEqual(perimeter(5), 20)

        def test_perimeter_string_side(self):
                with self.assertRaises(TypeError):
                        perimeter("5")

        def test_perimeter_negative_side(self):
                with self.assertRaises(ValueError):
                        perimeter(-5)

