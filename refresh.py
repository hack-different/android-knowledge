"""Regenerate _data/devices.yaml and _data/releases.yaml with Python 3.10+ and PyYAML."""
import csv
import hashlib
import html
import io
import re
import sys
from pathlib import Path
from urllib.request import urlopen

import yaml

ROOT = Path(__file__).resolve().parent
PLAY = 'https://storage.googleapis.com/play_public/supported_devices.csv'
AOSP = 'https://source.android.com/docs/setup/reference/build-numbers?hl=en'
CREDITS = ['rickmark']

DESCRIPTIONS = {
    'devices': 'Android devices by retail brand, marketing name, device and model from the Google Play '
               'supported devices list, and AOSP device codenames',
    'releases': 'Android releases with API and CTS levels, AOSP build IDs with their source tags, '
                'and Honeycomb builds, from the AOSP build numbers page',
}


def rows(table):
    for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>', table, re.S):
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>', row, re.S)
        if cells:
            yield [' '.join(html.unescape(re.sub('<[^>]+>', ' ', cell)).split()) for cell in cells]


def generate(play, aosp):
    """Return {file name: {collection: records}} parsed from the raw Play CSV and AOSP HTML."""
    devices = csv.reader(io.StringIO(play.decode('utf-16')))
    if next(devices) != ['Retail Branding', 'Marketing Name', 'Device', 'Model']:
        raise ValueError('Unexpected Google Play header')
    columns = ['brand', 'name', 'device', 'model']
    tables = re.findall(r'<table\b[^>]*>(.*?)</table>', aosp.decode(), re.S)
    result = {'devices': [dict(zip(columns, row, strict=True)) for row in devices]}
    specs = [('releases', 'codename version api cts quarter'), ('builds', 'build tag version devices patch'),
             ('honeycomb_builds', 'build tag notes'), ('codenames', 'name device')]
    for table, (kind, fields) in zip(tables, specs, strict=True):
        result[kind] = [dict(zip(fields.split(), row, strict=True)) for row in rows(table)]
    if not all(result.values()) or not result['releases'][0]['api'].startswith('API level'):
        raise ValueError('Check upstream tables')
    checksums = {url: hashlib.sha256(raw).hexdigest() for url, raw in [(PLAY, play), (AOSP, aosp)]}
    layout = {'devices': ([PLAY, AOSP], ['devices', 'codenames']),
              'releases': ([AOSP], ['releases', 'builds', 'honeycomb_builds'])}
    files = {}
    for name, (sources, collections) in layout.items():
        metadata = {'description': DESCRIPTIONS[name], 'credits': CREDITS, 'sources': sources,
                    'source_sha256': {url: checksums[url] for url in sources}, 'collections': collections}
        files[name] = {'metadata': metadata, **{c: result[c] for c in collections}}
    return files


def dump(document):
    """Block-style metadata, then one record per line so diffs between refreshes stay readable."""
    dumper = getattr(yaml, 'CSafeDumper', yaml.SafeDumper)
    options = {'Dumper': dumper, 'sort_keys': False, 'allow_unicode': True, 'width': 2 ** 31 - 1}
    head = yaml.dump({'metadata': document['metadata']}, default_flow_style=False, **options)
    body = yaml.dump({k: v for k, v in document.items() if k != 'metadata'}, default_flow_style=None, **options)
    return '---\n' + head + body

if __name__ == '__main__':
    raw = ([Path(p).read_bytes() for p in sys.argv[1:]] if len(sys.argv) > 1 else
           [urlopen(url, timeout=60).read() for url in (PLAY, AOSP)])
    for name, document in generate(*raw).items():
        (ROOT / '_data' / (name + '.yaml')).write_text(dump(document), encoding='utf-8')
        print(name, {k: len(v) for k, v in document.items() if k != 'metadata'})
