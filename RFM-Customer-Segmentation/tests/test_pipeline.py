import sys, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cleaning import clean_transactions
from rfm import build_rfm

class TestRFM(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame([
            ["1","A","2025-01-01",2,10,"Completed"],
            ["2","A","2025-01-10",1,20,"Completed"],
            ["3","B","2025-01-05",1,15,"Cancelled"],
            ["4","B","2025-01-08",2,5,"Completed"],
        ], columns=["OrderID","CustomerID","OrderDate","Quantity","UnitPrice","Status"])
    def test_cancelled_removed(self):
        clean = clean_transactions(self.raw)
        self.assertEqual(len(clean), 3)
        self.assertEqual(clean.Revenue.sum(), 50)
    def test_rfm_customers(self):
        rfm = build_rfm(clean_transactions(self.raw), snapshot_date="2025-01-11")
        self.assertEqual(set(rfm.CustomerID), {"A","B"})
    def test_empty(self):
        self.assertTrue(build_rfm(clean_transactions(self.raw.iloc[:0])).empty)

if __name__ == "__main__": unittest.main()
