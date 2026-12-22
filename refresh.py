"""Regenerate normalized public identifiers with Python 3.10+."""
import csv
import hashlib
import html
import io
import json
import re
import sys
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
PLAY = 'https://storage.googleapis.com/play_public/supported_devices.csv'
AOSP = 'https://source.android.com/docs/setup/reference/build-numbers?hl=en'


def rows(table):
    for row in re.findall(r'<tr\b[^>]*>(.*?)</tr>', table, re.S):
        cells = re.findall(r'<td\b[^>]*>(.*?)</td>', row, re.S)
        if cells:
            yield [' '.join(html.unescape(re.sub('<[^>]+>', ' ', cell)).split()) for cell in cells]


def generate(play, aosp):
    devices = csv.reader(io.StringIO(play.decode('utf-16')))
    if next(devices) != ['Retail Branding', 'Marketing Name', 'Device', 'Model']:
        raise ValueError('Unexpected Google Play header')
    columns = ['brand', 'name', 'device', 'model']
    records = [dict(zip(columns, row, strict=True)) for row in devices]
    tables = re.findall(r'<table\b[^>]*>(.*?)</table>', aosp.decode(), re.S)
    result = {'devices': records}
    specs = [('releases', 'codename version api cts quarter'), ('builds', 'build tag version devices patch'),
             ('honeycomb', 'build tag notes'), ('codenames', 'name device')]
    for table, (kind, fields) in zip(tables, specs, strict=True):
        result[kind] = [dict(zip(fields.split(), row, strict=True)) for row in rows(table)]
    if not all(result.values()) or not result['releases'][0]['api'].startswith('API level'):
        raise ValueError('Check upstream tables')
    result['sources'] = [{'url': url, 'sha256': hashlib.sha256(raw).hexdigest()}
                         for url, raw in [(PLAY, play), (AOSP, aosp)]]
    return result


if __name__ == '__main__':
    raw = ([Path(p).read_bytes() for p in sys.argv[1:]] if len(sys.argv) > 1 else
           [urlopen(url, timeout=60).read() for url in (PLAY, AOSP)])
    for name, records in generate(*raw).items():
        lines = [json.dumps(record, ensure_ascii=False) for record in records]
        (ROOT / 'data' / (name + '.json')).write_text('[\n' + ',\n'.join(lines) + '\n]\n', encoding='utf-8')
        print(name, len(records))
