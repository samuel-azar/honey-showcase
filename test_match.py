from dataclasses import replace
import unittest
from match import Dog, suggest


class MatchTest(unittest.TestCase):
    def test_filters_and_order(self):
        a = Dog('A', 3, frozenset(['pm']), frozenset(['walk']))
        b = replace(a, name='B')
        c = replace(a, name='C', energy=5)
        self.assertEqual([r[1] for r in suggest(a, [
            a, c, b, replace(b, times=frozenset()), replace(b, opted_in=False),
            replace(b, styles=frozenset(['fetch']))])], ['B', 'C'])
        self.assertFalse(suggest(replace(a, opted_in=False), [b]))
