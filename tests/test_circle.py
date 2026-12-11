import unittest
from figures.circle import area, perimeter

class TestCircle(unittest.TestCase):

        def test_area(self):
                self.assertAlmostEqual(area(5), 78.53981633974483)

        def test_area_zero(self):
                self.assertAlmostEqual(area(0), 0)

        def test_area_one(self):
                self.assertAlmostEqual(area(1), 3.141592653589793)

        def test_area_radius_100(self):
                self.assertAlmostEqual(area(100), 31415.926535897932)

        def test_area_string_radius(self):
                with self.assertRaises(TypeError):
                        area("5")

        def test_area_negative_radius(self):
                with self.assertRaises(ValueError):
                        area(-5)    


        def test_perimeter(self):
                self.assertAlmostEqual(perimeter(10), 62.83185307179586)

        def test_perimeter_null(self):
                self.assertAlmostEqual(perimeter(0), 0)

        def test_perimeter_one(self):
                self.assertAlmostEqual(perimeter(1), 6.283185307179586)

        def test_perimeter_radius_two(self):
                self.assertAlmostEqual(perimeter(2), 12.566370614359172)

        def test_perimeter_string_radius(self):
                with self.assertRaises(TypeError):
                        perimeter("5")

        def test_perimeter_negative_radius(self):
                with self.assertRaises(ValueError):
                        area(-5) 

