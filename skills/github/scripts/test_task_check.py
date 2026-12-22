import unittest
from task_check import check
class TestCheck(unittest.TestCase):
    def test_missing(self):
        self.assertTrue(check({},{"required":["purpose"]}))
    def test_valid(self):
        self.assertEqual(check({"purpose":{"description":"test","status":"planned"}},{"required":["purpose"]}),[])
    def test_evidence(self):
        self.assertTrue(check({"purpose":{"description":"test","status":"verified"}},{"required":["purpose"]}))
if __name__=="__main__":
    unittest.main()
