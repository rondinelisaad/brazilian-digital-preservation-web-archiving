import unittest
import pandas as pd
from verify_regression import compare
class RegressionTests(unittest.TestCase):
    def setUp(self):
        self.a=pd.DataFrame({'periodico_canonico':['A','B'],'artigos':[2,2],'acumulado':[2,4],'zona':[1,1]})
    def test_ties(self):
        b=self.a.iloc[::-1].reset_index(drop=True).copy(); b['acumulado']=[2,4]
        compare(self.a,b,'x_bradford.csv')
    def test_bad_cumulative(self):
        b=self.a.copy(); b.loc[1,'acumulado']=5
        with self.assertRaises(AssertionError): compare(self.a,b,'x_bradford.csv')
    def test_changed_zone(self):
        b=self.a.copy(); b.loc[1,'zona']=2
        with self.assertRaises(AssertionError): compare(self.a,b,'x_bradford.csv')
    def test_changed_metric(self):
        with self.assertRaises(AssertionError): compare(pd.DataFrame({'HHI':[.1]}),pd.DataFrame({'HHI':[.2]}),'x.csv')
if __name__=='__main__': unittest.main()
