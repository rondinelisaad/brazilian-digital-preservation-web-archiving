import sys, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from temporal import apply_temporal
class TemporalTests(unittest.TestCase):
    def setUp(self):
        self.a=pd.DataFrame({'id':['a','b','c'],'ano':['2024','2020',''],'data_publicacao':['2024-01-01','2021-01-01','2019-01-01']})
        self.t=pd.DataFrame({'id':['a'],'ano_proposto':['2022'],'ano_analitico':['2024'],'status':['PROPOSTA']}).set_index('id')
    def test_priority(self):
        self.assertEqual(apply_temporal(self.a,self.t,2010,2025).ano_analitico.tolist(),[2022,2020,2019])
    def test_outside(self):
        self.t.loc['a','ano_proposto']='2026'
        with self.assertRaises(AssertionError): apply_temporal(self.a,self.t,2010,2025)
    def test_unknown(self):
        self.t.index=['unknown']
        with self.assertRaises(AssertionError): apply_temporal(self.a,self.t,2010,2025)
    def test_stale(self):
        self.t.loc['a','ano_analitico']='2023'
        with self.assertRaises(AssertionError): apply_temporal(self.a,self.t,2010,2025)
