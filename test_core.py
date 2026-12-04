import unittest,tempfile
from pathlib import Path
from core import *
class Tests(unittest.TestCase):
    def test_score(self): self.assertEqual(score({'a':True,'b':False}),50)
    def test_empty(self): self.assertEqual(score({}),0)
    def test_duplicate(self): self.assertFalse(add_unique({'Water':False},' water '))
    def test_add(self):
        d={}; self.assertTrue(add_unique(d,'Water')); self.assertEqual(d,{'Water':False})
    def test_blank(self): self.assertFalse(add_unique({},' '))
    def test_save(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.json'; save(p,{'checks':{}}); self.assertEqual(load(p),{'checks':{}})
    def test_expiry(self): self.assertEqual(Supply('Water','2000-01-01').status(),'Expired')
if __name__=='__main__': unittest.main()
