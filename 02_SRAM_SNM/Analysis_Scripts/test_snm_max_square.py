#!/usr/bin/env python3
"""Analytic synthetic known-case test; not a transistor simulation.

Define v1=c+a*u^2 and v2=c-a*u^2 for u in [-U,U].
Maximum rotated gap is 2*a*U^2; embedded square side is gap/sqrt(2),
thus sqrt(2)*a*U^2. With a=0.5 and U=0.5, exact expected side is
sqrt(2)/8 = 0.176776695... V in both lobes.
"""

import unittest

import numpy as np

from snm_max_square import rotated_lobe_margins


class RotatedSNMTests(unittest.TestCase):
    def test_symmetric_rotated_parabolas(self):
        u = np.linspace(-0.5, 0.5, 4001)
        a = 0.5
        c = 1 / np.sqrt(2)
        v1 = c + a * u * u
        v2 = c - a * u * u
        x1 = (v1 + u) / np.sqrt(2)
        y1 = (v1 - u) / np.sqrt(2)
        x2 = (v2 + u) / np.sqrt(2)
        y2 = (v2 - u) / np.sqrt(2)
        result = rotated_lobe_margins(x1, y1, x2, y2, n=4001)
        expected = np.sqrt(2) * a * 0.5**2

        self.assertAlmostEqual(
            result["left_lobe"]["snm_v"], expected, places=5
        )
        self.assertAlmostEqual(
            result["right_lobe"]["snm_v"], expected, places=5
        )
        self.assertAlmostEqual(result["snm_v"], expected, places=5)


if __name__ == "__main__":
    unittest.main()
