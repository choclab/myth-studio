"""Rebuild the portable single-file edition with Python 3 (no dependencies)."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
page = (root / 'index.html').read_bytes().decode('utf-8')
marker = 'const [people,props,scenes,art]='
start = page.index(marker) + len(marker)
catalogue, length = json.JSONDecoder().raw_decode(page[start:])
art = catalogue[3]
offset = start + length + len('</script>')
tag = re.compile(r'<script src="(art/part-[0-9]+\.js)"></script>')
while True:
    match = tag.match(page, offset)
    if not match:
        break
    data = (root / match[1]).read_text(encoding='utf-8').strip()
    if not data.startswith('Object.assign(art,') or not data.endswith(');'):
        raise ValueError('Unexpected artwork format in ' + match[1])
    art.update(json.loads(data[len('Object.assign(art,'):-2]))
    offset = match.end()
if len(art) != 362:
    raise ValueError('Expected 362 pictures. Check the art folder.')
embedded = json.dumps(catalogue, ensure_ascii=False, separators=(',', ':'))
output = root / 'MythStudio.html'
output.write_bytes((page[:start] + embedded + '</script>' + page[offset:]).encode('utf-8'))
print('Saved', output)
