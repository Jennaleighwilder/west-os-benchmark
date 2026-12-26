import unittest
from comparison_guard import qualify
class ComparisonTests(unittest.TestCase):
    def test_tradeoff_not_dominance(self):
        a=dict(cascade_failures=1,total_harm=2,false_positives=0,ticks_unstable=1)
        b=dict(cascade_failures=2,total_harm=1,false_positives=0,ticks_unstable=1)
        self.assertEqual(qualify(a,b)["status"],"tradeoff_or_no_improvement")
        self.assertEqual(qualify({},b)["status"],"unresolved")
