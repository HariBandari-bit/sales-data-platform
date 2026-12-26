import unittest, sqlite3, tempfile, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","src","ingestion"))
from api_extractor import load
class TestPipeline(unittest.TestCase):
    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            db=os.path.join(d,"w.db"); good,bad=load(db)
            con=sqlite3.connect(db); rev=con.execute("select revenue from fct_sales").fetchone()[0]
            self.assertEqual((good,bad),(2,2)); self.assertEqual(rev,200.5)
if __name__=="__main__": unittest.main()
