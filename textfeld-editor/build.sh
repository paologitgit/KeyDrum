#!/usr/bin/env bash
# Baut die eigenständige Datei textfeld-editor.html.
# Eingebettet werden die Bibliotheken sowie einige Basisschriften aus schriften/,
# damit der Editor auch ohne Internet und ohne Schriftenordner funktioniert.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import json, os, re
BASIS = ['andika', 'atkinson-hyperlegible', 'source-sans-3', 'lora', 'playfair-display', 'caveat']
src = open('src/editor.html', encoding='utf-8').read()
ot = open('vendor/opentype.min.js', encoding='utf-8').read()
jp = open('vendor/jspdf.umd.min.js', encoding='utf-8').read()
idx = open('schriften/index.js', encoding='utf-8').read()
fonts = json.loads(idx[idx.index('['):idx.rindex(']') + 1])
base, data = [], []
for f in fonts:
    if f['id'] not in BASIS: continue
    vs = [v for v in f['variants'] if v.split('-')[0] in ('400', '700')]
    for v in vs:
        data.append(open('schriften/%s/%s-%s.js' % (f['id'], f['id'], v), encoding='utf-8').read())
    base.append(dict(f, variants=vs, weights=sorted({int(v.split('-')[0]) for v in vs}),
                     styles=sorted({v.split('-')[1] for v in vs}), builtin=True))
fontjs = ('window.TEXTFELD_BASE_FONTS = ' + json.dumps(base, ensure_ascii=False) + ';\n'
          'window.__baseFontData = [];\nfunction textfeldEditorFont(){ window.__baseFontData.push(arguments); }\n' + ''.join(data))
import datetime
src = src.replace('__VERSION__', datetime.date.today().strftime('%d.%m.%Y') + ' (mit Offline-Schriften)')
out = src.replace('<!--LIB:OPENTYPE-->', '<script>' + ot + '</script>') \
         .replace('<!--LIB:JSPDF-->', '<script>' + jp + '</script>') \
         .replace('<!--LIB:BASEFONTS-->', '<script>' + fontjs + '</script>')
open('textfeld-editor.html', 'w', encoding='utf-8').write(out)
print('textfeld-editor.html geschrieben (%d Basisschriften, %.1f MB)' % (len(base), len(out) / 1e6))
PY
