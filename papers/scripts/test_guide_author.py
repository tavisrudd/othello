"""Offline regression cases for evolving guide notation."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from guide_author import changed, inventory, review
from guide_symbols import resolve, unique


class GuideAuthor(unittest.TestCase):
    def test_collision_and_suggestions(self):
        entries = [dict(scope=s,forms=[f],title=s)
                   for s,f in [('code','c'),('count','c'),('check','H')]]
        report = review({'1.1.1':['c = H + x']},{},entries)
        self.assertEqual(report['counts'],dict(ambiguous=1,suggested=1,unresolved=1))
        self.assertEqual(len(report['candidates'][0]['options']),2)

    def test_block_override_and_unused(self):
        scopes = {'1':{'c':1},'1.2':{'c':2,'z':3},'1.2.3':{'c':4}}
        runs = {k:['c'] for k in ['1.1.1','1.2.1','1.2.3']}
        self.assertEqual(review(runs,scopes,[])['absent_spellings'],[['1.2','z']])
        self.assertEqual(changed(runs,dict(runs,**{'1.2.3':['x']})),['1.2.3'])

    def test_panel_indices(self):
        blocks = [dict(column=2,kind=k,value=v) for k,v in
                  [('heading','Example'),('diagram',''),('prose','$x$ and $y$')]]
        runs = inventory([dict(number=1,title='T',blocks=blocks)],True)
        self.assertEqual(runs,{'1.2.2':['x','y']})

    def test_titles(self):
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/'notation.json'
            path.write_text(json.dumps(dict(titles=['A','B'])))
            with self.assertRaisesRegex(ValueError,'plate order'):
                resolve('example',['B','A'],path)

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}',object_pairs_hook=unique)


if __name__=='__main__':
    unittest.main()
