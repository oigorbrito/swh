import unittest
from scripts.relative_controls import mixture

class RelativeControlsTests(unittest.TestCase):
    def test_endpoints(self):
        self.assertEqual(mixture(1,.5,3,.75,1,.5),(0,.5,0))
        self.assertEqual(mixture(1,.5,3,.75,3,.75),(1,.75,0))
    def test_plan_execute(self):
        self.assertAlmostEqual(mixture(.036,212/339,1,245/339,.179,235/339)[2],5.340640644316331)
    def test_open_stage(self):
        self.assertLess(mixture(11,228/339,110,259/339,88,82/113)[2],0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            mixture(1,.5,3,.75,4,.8)
