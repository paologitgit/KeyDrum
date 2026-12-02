#!/usr/bin/env bash
# Baut die eigenständige Datei textfeld-editor.html (Bibliotheken werden eingebettet).
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
src = open('src/editor.html', encoding='utf-8').read()
ot = open('vendor/opentype.min.js', encoding='utf-8').read()
jp = open('vendor/jspdf.umd.min.js', encoding='utf-8').read()
out = src.replace('<!--LIB:OPENTYPE-->', '<script>' + ot + '</script>') \
         .replace('<!--LIB:JSPDF-->', '<script>' + jp + '</script>')
open('textfeld-editor.html', 'w', encoding='utf-8').write(out)
print('textfeld-editor.html geschrieben')
PY
