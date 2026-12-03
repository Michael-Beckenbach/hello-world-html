"""Validate an approved Power Automate email proposal and merge new sizes."""
import html
import json
import math
import os
import pathlib
import sys
from html.parser import HTMLParser

BEGIN = 'MANUAL_SIZES_JSON_BEGIN'
END = 'MANUAL_SIZES_JSON_END'
DATABASE = pathlib.Path('capacity-planner/manual-sizes/manual-sizes.json')

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
    def handle_data(self, data):
        self.parts.append(data)
    def handle_starttag(self, tag, attrs):
        if tag.lower() in ('br', 'p', 'div', 'tr'):
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if tag.lower() in ('p', 'div', 'tr'):
            self.parts.append('\n')

def check_entries(data, limit=None):
    if not isinstance(data, dict) or data.get('version') != 1 or not isinstance(data.get('entries'), list):
        raise ValueError('Expected version 1 and an entries array')
    if limit is not None and len(data['entries']) > limit:
        raise ValueError('Maximum 100 entries per proposal')
    result = {}
    for item in data['entries']:
        if not isinstance(item, dict):
            raise ValueError('Each entry must be an object')
        sku, area = item.get('sku'), item.get('areaCm2')
        if not isinstance(sku, str) or not sku.strip() or len(sku.strip()) > 120 or any(ord(c) < 32 for c in sku):
            raise ValueError('Invalid article number')
        if isinstance(area, bool) or not isinstance(area, (int, float)) or not math.isfinite(area) or area <= 0:
            raise ValueError('Area must be a positive finite number')
        sku = sku.strip()
        key = sku.upper()
        if key in result:
            raise ValueError('Duplicate article number: ' + sku)
        result[key] = {'sku': sku, 'areaCm2': area}
    return result

def parse_body(body):
    if not isinstance(body, str) or len(body) > 50000:
        raise ValueError('Missing or oversized email body')
    parser = TextExtractor()
    parser.feed(body)
    text = ''.join(parser.parts)
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        raise ValueError('Proposal markers must appear exactly once')
    start = text.index(BEGIN) + len(BEGIN)
    end = text.index(END)
    if end <= start:
        raise ValueError('Proposal markers are out of order')
    parsed = json.loads(text[start:end].strip())
    items = check_entries(parsed, limit=100)
    if not items:
        raise ValueError('Proposal contains no entries')
    return items

def main():
    event_path = os.environ.get('GITHUB_EVENT_PATH')
    if not event_path:
        raise ValueError('Missing GitHub event')
    event = json.loads(pathlib.Path(event_path).read_text(encoding='utf-8'))
    payload = event.get('client_payload')
    if not isinstance(payload, dict) or payload.get('schema') != 'manual_sizes_v1' or payload.get('approval') != 'Approve':
        raise ValueError('Expected approved manual sizes payload')
    proposed = parse_body(payload.get('emailBody'))
    current = json.loads(DATABASE.read_text(encoding='utf-8'))
    stored = check_entries(current)
    conflicts = [item['sku'] for key, item in proposed.items() if key in stored and stored[key]['areaCm2'] != item['areaCm2']]
    if conflicts:
        raise ValueError('Existing sizes differ; no entries changed: ' + ', '.join(conflicts))
    new_items = [item for key, item in proposed.items() if key not in stored]
    if not new_items:
        print('No new entries; database unchanged')
        return
    current['entries'].extend(new_items)
    current['entries'].sort(key=lambda entry: entry['sku'].upper())
    DATABASE.write_text(json.dumps(current, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    print('Added', len(new_items), 'validated article size(s)')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as error:
        print('Proposal rejected:', error, file=sys.stderr)
        sys.exit(1)

