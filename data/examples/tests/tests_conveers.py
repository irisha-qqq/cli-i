import unittest
from src.closure_2.pipeline import TaskPipeline
from src.closure_2.factories import create_priority_filter

class TestPipeline(unittest.TestCase):
    def test_pipeline_process(self):
        p = TaskPipeline([create_priority_filter(2)])
        tasks = [{"priority": 1}, {"priority": 3}]
        res = p.process(tasks)
        self.assertEqual(len(res), 1)
        
    def test_pipeline_len(self):
        p = TaskPipeline([create_priority_filter(2), create_priority_filter(3)])
        self.assertEqual(len(p), 2)