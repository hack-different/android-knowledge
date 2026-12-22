import json
import unittest
from pathlib import Path

def load(key):
    return json.loads((Path(__file__).parent / 'data' / (key + '.json')).read_text(encoding='utf-8'))

class Knowledge(unittest.TestCase):
    def test_play(self):
        items = load('devices')
        self.assertGreater(len(items), 50000)
        self.assertEqual(len(items), len({tuple(row.values()) for row in items}))
        self.assertTrue(all(set(row) == {'brand','name','device','model'} for row in items))

    def test_android(self):
        self.assertIn({'name': 'Pixel 7', 'device': 'panther'}, load('codenames'))
        self.assertTrue(any(row['device'] == 'panther' and row['brand'] == 'Google' for row in load('devices')))
        self.assertTrue(any(row['version'] == '1.0' and row['api'] == 'API level 1' for row in load('releases')))
        self.assertGreater(len(load('builds')), 1000)
        self.assertTrue(any(row['build'] == 'HRI39' for row in load('honeycomb')))
