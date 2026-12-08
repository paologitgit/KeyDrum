#!/usr/bin/env python3
"""Erstellt den Ordner schriften/ für die Offline-Nutzung des Textfeld-Editors.

Holt die ausgewählten Schriften als npm-Pakete von Fontsource (@fontsource/<id>),
wandelt die lateinischen WOFF-Dateien in TrueType (TTF) um und legt sie als
kleine JavaScript-Dateien ab. So kann der Editor sie auch ohne Internet und
direkt von der Festplatte (file://) laden.

Aufruf:  python3 schriften-erstellen.py   (benötigt npm und fontTools)
"""
import base64, io, json, os, shutil, subprocess, sys, tarfile, tempfile
from fontTools.ttLib import TTFont

FONTS = [
    # Sans Serif (gut lesbar, für Unterrichtsmaterial)
    'andika', 'atkinson-hyperlegible', 'lexend', 'source-sans-3', 'open-sans', 'roboto', 'lato',
    'noto-sans', 'pt-sans', 'nunito', 'nunito-sans', 'inter', 'work-sans', 'fira-sans', 'montserrat',
    'raleway', 'poppins', 'ubuntu', 'barlow', 'karla', 'mulish', 'rubik', 'quicksand', 'josefin-sans', 'oswald',
    # Serif
    'playfair-display', 'merriweather', 'lora', 'source-serif-4', 'pt-serif', 'libre-baskerville',
    'eb-garamond', 'crimson-text', 'noto-serif', 'bitter', 'roboto-slab', 'zilla-slab', 'cormorant-garamond',
    # Display
    'bebas-neue', 'abril-fatface', 'alfa-slab-one', 'righteous', 'lobster', 'fredoka', 'bangers', 'anton',
    # Handschrift
    'caveat', 'dancing-script', 'pacifico', 'indie-flower', 'patrick-hand', 'kalam', 'shadows-into-light',
    'gloria-hallelujah', 'playpen-sans', 'architects-daughter', 'permanent-marker', 'amatic-sc', 'comic-neue',
    # Monospace
    'roboto-mono', 'source-code-pro', 'jetbrains-mono', 'courier-prime', 'ibm-plex-mono',
]

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, 'schriften')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(os.path.join(out, 'lizenzen'))

index, total = [], 0
with tempfile.TemporaryDirectory() as tmp:
    for fid in FONTS:
        try:
            tgz = subprocess.run(['npm', 'pack', '-q', '@fontsource/' + fid], cwd=tmp, check=True,
                                 capture_output=True, text=True).stdout.strip().splitlines()[-1]
        except subprocess.CalledProcessError:
            print('  übersprungen (nicht gefunden):', fid); continue
        with tarfile.open(os.path.join(tmp, tgz)) as tf:
            names = tf.getnames()
            meta = json.load(tf.extractfile('package/metadata.json'))
            lic = tf.extractfile('package/LICENSE').read() if 'package/LICENSE' in names else b''
            variants = []
            os.makedirs(os.path.join(out, fid), exist_ok=True)
            for w in meta['weights']:
                for st in meta['styles']:
                    member = 'package/files/%s-latin-%s-%s.woff' % (fid, w, st)
                    if member not in names: continue
                    font = TTFont(io.BytesIO(tf.extractfile(member).read()))
                    font.flavor = None                      # WOFF -> TTF
                    buf = io.BytesIO(); font.save(buf); data = buf.getvalue()
                    js = 'textfeldEditorFont(%s,%d,%s,"%s");\n' % (json.dumps(fid), w, json.dumps(st), base64.b64encode(data).decode())
                    with open(os.path.join(out, fid, '%s-%s-%s.js' % (fid, w, st)), 'w') as f: f.write(js)
                    variants.append([w, st]); total += len(js)
        if not variants:
            shutil.rmtree(os.path.join(out, fid)); print('  übersprungen (keine Dateien):', fid); continue
        with open(os.path.join(out, 'lizenzen', fid + '.txt'), 'wb') as f:
            attribution = (meta.get('license') or {}).get('attribution', '')
            f.write(('%s – Lizenz: %s\n%s\n\n' % (meta['family'], (meta.get('license') or {}).get('type', ''), attribution)).encode() + lic)
        index.append({'id': fid, 'family': meta['family'], 'category': meta.get('category', 'other'),
                      'weights': sorted({v[0] for v in variants}), 'styles': sorted({v[1] for v in variants}),
                      'variants': ['%s-%s' % (w, s) for w, s in variants]})
        print('  %-24s %2d %s' % (meta['family'], len(variants), 'Schnitt' if len(variants) == 1 else 'Schnitte'))

index.sort(key=lambda x: x['family'].lower())
with open(os.path.join(out, 'index.js'), 'w', encoding='utf-8') as f:
    f.write('/* Offline-Schriften für den Textfeld-Editor – erzeugt mit schriften-erstellen.py */\n')
    f.write('window.TEXTFELD_OFFLINE_FONTS = ' + json.dumps(index, ensure_ascii=False, indent=0) + ';\n')
with open(os.path.join(out, 'LIESMICH.txt'), 'w', encoding='utf-8') as f:
    f.write('Offline-Schriften für den Textfeld-Editor\n\n'
            'Dieser Ordner muss im selben Ordner wie textfeld-editor.html liegen.\n'
            'Alle Schriften stehen unter freien Lizenzen (meist SIL Open Font License); siehe Ordner „lizenzen“.\n'
            'Quelle: Fontsource (fontsource.org), lateinischer Zeichensatz (inkl. Umlaute und Sonderzeichen).\n')
print('%d Schriftfamilien, %.1f MB' % (len(index), total / 1e6))
