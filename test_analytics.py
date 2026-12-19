import unittest
import pandas as pd
from analytics import summarize,prepare
class AnalyticsTests(unittest.TestCase):
    def test_totals(self):
        df=pd.read_csv("orders.csv")
        k,months,groups=summarize(df)
        self.assertEqual(k["orders"],5)
        self.assertEqual(k["revenue"],940)
        self.assertEqual(k["profit"],380)
        self.assertEqual(len(months),3)
        self.assertEqual(len(groups),3)
        self.assertEqual(summarize(df,"Food")[0]["revenue"],210)
    def test_duplicate(self):
        d=pd.read_csv("orders.csv")
        with self.assertRaises(ValueError): prepare(pd.concat([d,d]))
