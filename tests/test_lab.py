import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT/'studies/001-reveal'
sys.path.insert(0,str(STUDY))
import replay


class Study(unittest.TestCase):
    def test_replay(self):
        expected = json.loads((STUDY/'observations.json').read_text())
        self.assertEqual({str(r):replay.audit(r) for r in (18,126,90)},expected)

    def test_rule_order(self):
        for x in replay.product((0,1),repeat=3):
            a,b,c=x
            self.assertEqual(replay.step(90,x),(a^c,))
            self.assertEqual(replay.step(126,x),(int(not a==b==c),))
            self.assertEqual(replay.step(18,x),((1-b)*(a^c),))

    def test_ambiguity_witnesses(self):
        data=json.loads((STUDY/'observations.json').read_text())
        for rule,row in data.items():
            for mask,record in row['decoding'].items():
                if not record['ambiguous']:
                    self.assertIsNone(record['witness'])
                    continue
                x,y=[tuple(map(int,w)) for w in record['witness']]
                self.assertNotEqual(x[6],y[6])
                self.assertEqual(replay.jet(int(rule),x),replay.jet(int(rule),y))
                if mask!='passive':
                    for i in map(int,mask.split(',')):
                        self.assertEqual(replay.jet(int(rule),replay.flip(x,i)),
                                         replay.jet(int(rule),replay.flip(y,i)))


class Archive(unittest.TestCase):
    def test_index(self):
        data=json.loads((ROOT/'archive/catalog.json').read_text())
        self.assertEqual([len(data[k]) for k in ('notes','nodes','edges')],[166,204,301])
        for source,kind,target in data['edges']:
            self.assertIn(source,data['nodes'])
            self.assertIn(target,data['nodes'])
        for n in data['nodes'].values():
            self.assertTrue(set(n['research'])<=data['notes'].keys())
        self.assertEqual(data['nodes']['affine-converse']['status'],'refuted')
        self.assertEqual(set(data['drafts']),{'330','331','332','334'})
