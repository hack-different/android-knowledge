import functools
import os
import re
import unittest
from pathlib import Path

try:
    import yaml
except ImportError:  # PyYAML is installed in CI; locally `pip install pyyaml`
    yaml = None

YAML_DIR = Path(__file__).parent / '_data'
YAML_NAME = re.compile(r'^[a-z0-9]+(?:_[a-z0-9]+)*\.yaml$')

if yaml:
    class UniqueKeyLoader(getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
        """Safe loader (libyaml when available) that rejects a key repeated within one mapping."""

    def _unique_mapping(loader, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None, None, f'duplicate key {key!r}', key_node.start_mark)
            seen.add(key)
        return loader.construct_mapping(node, deep)

    UniqueKeyLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)


@functools.lru_cache(maxsize=None)
def documents(path):
    return list(yaml.load_all(path.read_text(encoding='utf-8'), Loader=UniqueKeyLoader))


def load(name):
    return documents(YAML_DIR / (name + '.yaml'))[0]


class YamlTestCase(unittest.TestCase):
    def setUp(self):
        if yaml is None:
            if os.environ.get('CI'):
                self.fail('PyYAML is required in CI')
            self.skipTest('PyYAML not installed')


class Knowledge(YamlTestCase):
    def test_play(self):
        items = load('devices')['devices']
        self.assertGreater(len(items), 50000)
        self.assertEqual(len(items), len({tuple(row.values()) for row in items}))
        self.assertTrue(all(set(row) == {'brand', 'name', 'device', 'model'} for row in items))

    def test_android(self):
        devices, releases = load('devices'), load('releases')
        self.assertIn({'name': 'Pixel 7', 'device': 'panther'}, devices['codenames'])
        self.assertTrue(any(row['device'] == 'panther' and row['brand'] == 'Google' for row in devices['devices']))
        self.assertTrue(any(row['version'] == '1.0' and row['api'] == 'API level 1' for row in releases['releases']))
        self.assertGreater(len(releases['builds']), 1000)
        self.assertTrue(any(row['build'] == 'HRI39' for row in releases['honeycomb_builds']))

    def test_strings(self):
        # Keep identifiers such as API levels and model numbers as strings, never YAML numbers or booleans.
        for name in ('devices', 'releases'):
            doc = load(name)
            for collection in doc['metadata']['collections']:
                with self.subTest(file=name, collection=collection):
                    self.assertTrue(all(isinstance(v, str) for row in doc[collection] for v in row.values()))


class YamlData(YamlTestCase):
    """Every _data/*.yaml follows the apple-knowledge layout (see CONTRIBUTING.md)."""

    def files(self):
        return sorted(YAML_DIR.iterdir()) if YAML_DIR.is_dir() else []

    def test_names(self):
        for path in self.files():
            with self.subTest(file=path.name):
                self.assertTrue(path.is_file(), 'Keep _data flat, one file per subject')
                self.assertRegex(path.name, YAML_NAME,
                                 'Use _data/lowercase_snake_case.yaml')

    def test_layout(self):
        for path in self.files():
            if not path.name.endswith('.yaml'):
                continue
            with self.subTest(file=path.name):
                docs = documents(path)
                self.assertEqual(len(docs), 1, 'Exactly one YAML document')
                doc = docs[0]
                self.assertIsInstance(doc, dict)
                self.assertEqual(next(iter(doc)), 'metadata', 'metadata comes first')

                meta = doc['metadata']
                self.assertIsInstance(meta, dict)
                self.assertIsInstance(meta.get('description'), str)
                self.assertTrue(meta['description'].strip(), 'metadata.description is empty')
                for field in ('credits', 'collections'):
                    self.assertIsInstance(meta.get(field), list, f'metadata.{field} must be a list')
                    self.assertTrue(all(isinstance(v, str) and v for v in meta[field]),
                                    f'metadata.{field} holds non-empty strings')
                    self.assertEqual(len(meta[field]), len(set(meta[field])),
                                     f'metadata.{field} has duplicates')
                self.assertTrue(meta['collections'], 'List at least one collection')
                sources = meta.get('sources', [])
                self.assertIsInstance(sources, list)
                self.assertTrue(all(isinstance(s, str) and s.startswith('https://') for s in sources),
                                'metadata.sources holds HTTPS URLs')

                self.assertEqual(set(doc) - {'metadata'}, set(meta['collections']),
                                 'Top-level keys and metadata.collections must match')
                for name in meta['collections']:
                    self.assertRegex(name, r'^[a-z0-9]+(?:_[a-z0-9]+)*$')
                    self.assertIsInstance(doc[name], (dict, list),
                                          f'{name} must be a mapping or a list')
