import unittest
from src.closure_2.factories import create_priority_filter

class TestFactories(unittest.TestCase):
    def test_priority_filter(self):
        tasks = [{"priority": 1}, {"priority": 5}]
        f = create_priority_filter(3)
        self.assertEqual(len(list(filter(f, tasks))), 1)

    def test_empty_input(self):
        f = create_priority_filter(10)
        self.assertEqual(len(list(filter(f, []))), 0)