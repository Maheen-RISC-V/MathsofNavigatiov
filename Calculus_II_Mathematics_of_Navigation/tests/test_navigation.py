import math
import unittest
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from navigation import velocity_components, simulate_route, taylor_sin


class NavigationTests(unittest.TestCase):
    def test_heading_convention(self):
        east, north = velocity_components(10, 0)
        self.assertAlmostEqual(east, 0, places=10)
        self.assertAlmostEqual(north, 10, places=10)
        east, north = velocity_components(10, 90)
        self.assertAlmostEqual(east, 10, places=10)
        self.assertAlmostEqual(north, 0, places=10)

    def test_constant_north_route(self):
        result = simulate_route(
            heading=lambda t: 0.0,
            speed=lambda t: 10.0,
            duration_hours=2.0,
            steps=101,
        )
        self.assertAlmostEqual(result["distance_nm"], 20.0, places=8)
        self.assertAlmostEqual(result["north_displacement_nm"], 20.0, places=8)
        self.assertAlmostEqual(result["east_displacement_nm"], 0.0, places=8)

    def test_taylor_sine_near_zero(self):
        self.assertAlmostEqual(taylor_sin(0.2, terms=4), math.sin(0.2), places=9)


if __name__ == "__main__":
    unittest.main()
