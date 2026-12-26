import unittest, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","src","ingestion"))
from api_extractor import clean
class TestClean(unittest.TestCase):
    def test_duplicates_and_bad_rows(self):
        good,bad=clean([{"order_id":1,"customer_id":1,"amount":"10","order_date":"2026-12-26"},
                        {"order_id":1,"customer_id":1,"amount":"10","order_date":"2026-12-26"},
                        {"order_id":2,"customer_id":None,"amount":"5","order_date":"2026-12-26"}])
        self.assertEqual(len(good),1); self.assertEqual(len(bad),1)
if __name__=="__main__": unittest.main()
