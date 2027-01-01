"""Run python3 languages/check.py from a checkout before publishing NEXO."""
import hashlib
import base64
import json
import re
from pathlib import Path

folder = Path(__file__).resolve().parent
html = (folder.parent / 'index.html').read_text(encoding='utf-8')


def read(name):
    return json.loads((folder / (name + '.json')).read_text(encoding='utf-8'))


def embedded(name):
    return json.JSONDecoder().raw_decode(html.split('const ' + name + '=', 1)[1])[0]


def check(ok, message):
    if not ok:
        raise SystemExit(message)


packs = embedded('packs')
fr = packs['fr']['messages']
check(set(packs) == {'fr', 'en', 'de', 'es', 'pt-BR'}, 'Unexpected built-in locales')
for code, pack in packs.items():
    check(pack == read(code), f'{code}.json differs from index.html')
    check(pack['locale'] == code, f'Invalid locale for {code}')
    messages = pack['messages']
    check(messages.keys() == fr.keys(), f'Unexpected keys for {code}')
    for key, value in messages.items():
        check(isinstance(value, str) and value.strip(), f'Empty {code}.{key}')
    check(re.fullmatch('[a-zA-Z]{3}', messages['component_palette_channels']), f'Invalid RGB labels for {code}')

check(read('template') == dict(packs['fr'], locale='', name=''), 'Outdated template')
used = set(re.findall(r"nxLang\.tr\('(component_\w+)'\)", html))
for prefix, names in re.findall(r"nxLang\.group\('(\w+)','([^']+)'\)", html):
    used.update(f'component_{prefix}_{key}' for key in names.split())
check(used == {k for k in fr if k.startswith('component_')}, 'Component labels differ from template')
local = embedded('local23')
entries = read('catalog')['entries']
check(entries == local['entries'], 'Offline catalogue differs from online catalogue')
for entry in entries:
    code = entry['locale']
    pack = read('community/' + code)
    check(entry['keys'] == len(fr) and entry['count'] == len(pack['messages']), f'Invalid counts for {code}')
    check(pack['locale'] == code and pack['messages'].keys() <= fr.keys(), f'Invalid community pack {code}')
    if code == local['pack']['locale']:
        check(pack == local['pack'], 'Offline pack differs from community file')

script = max(re.findall(r'<script[^>]*>(.*?)</script>', html, re.S), key=len)
digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
check(f"script-src 'sha256-{digest}'" in html, 'Outdated script hash')
print(f'OK: {len(packs)} locales, {len(fr)} keys, template, catalogue, community files and CSP')
