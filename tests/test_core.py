import unittest
from robot_contact_interval_agreement import run
fixture = {'reference': [[0, 5], [2, 7]], 'annotation': [[4, 9]]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'intersection': 3, 'union': 9, 'reference_only': 4, 'annotation_only': 2})
    
    def test_touching_is_not_overlap(self):
        self.assertEqual(run({"reference":[[0,2]],"annotation":[[2,3]]})["intersection"],0)
