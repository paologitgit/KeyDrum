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
    # --- Gut lesbar / Unterricht ---
    'andika', 'atkinson-hyperlegible', 'atkinson-hyperlegible-next', 'lexend', 'lexend-deca', 'lexend-exa',
    'opendyslexic', 'inclusive-sans', 'readex-pro', 'comic-neue', 'sniglet', 'short-stack', 'schoolbell',
    # Schulschriften (Playwrite: CH = Schweiz, DE = Ausgangsschriften, AT = Österreich)
    'playwrite-ch', 'playwrite-de-grund', 'playwrite-de-la', 'playwrite-de-sas', 'playwrite-de-va', 'playwrite-at',
    'edu-sa-beginner', 'edu-nsw-act-foundation', 'edu-vic-wa-nt-beginner', 'edu-qld-beginner', 'edu-tas-beginner',
    # --- Sans Serif ---
    'source-sans-3', 'open-sans', 'roboto', 'roboto-condensed', 'lato', 'noto-sans', 'noto-sans-display', 'pt-sans',
    'pt-sans-narrow', 'pt-sans-caption', 'nunito', 'nunito-sans', 'inter', 'work-sans', 'fira-sans', 'fira-sans-condensed',
    'montserrat', 'montserrat-alternates', 'raleway', 'poppins', 'ubuntu', 'barlow', 'barlow-condensed',
    'barlow-semi-condensed', 'karla', 'mulish', 'rubik', 'quicksand', 'josefin-sans', 'oswald', 'ibm-plex-sans',
    'ibm-plex-sans-condensed', 'dm-sans', 'manrope', 'outfit', 'plus-jakarta-sans', 'figtree', 'sora', 'urbanist',
    'red-hat-display', 'red-hat-text', 'public-sans', 'hind', 'heebo', 'assistant', 'cabin', 'titillium-web', 'exo-2',
    'archivo', 'archivo-narrow', 'asap', 'asap-condensed', 'signika', 'maven-pro', 'overpass', 'oxygen', 'catamaran',
    'varela-round', 'kanit', 'prompt', 'mukta', 'arimo', 'questrial', 'alegreya-sans', 'encode-sans',
    'encode-sans-condensed', 'be-vietnam-pro', 'chivo', 'libre-franklin', 'sarabun', 'jost', 'league-spartan',
    'didact-gothic', 'abel', 'dosis', 'saira', 'saira-condensed', 'albert-sans', 'onest', 'golos-text',
    'schibsted-grotesk', 'instrument-sans', 'bricolage-grotesque', 'space-grotesk', 'hanken-grotesk', 'epilogue',
    'commissioner', 'comfortaa', 'tenor-sans', 'merriweather-sans', 'm-plus-rounded-1c', 'gothic-a1', 'cantarell',
    'source-sans-pro', 'noto-sans-mono', 'yantramanav', 'pontano-sans', 'mada', 'tajawal',
    # --- Serif ---
    'playfair-display', 'playfair-display-sc', 'merriweather', 'lora', 'source-serif-4', 'pt-serif', 'libre-baskerville',
    'eb-garamond', 'crimson-text', 'crimson-pro', 'noto-serif', 'noto-serif-display', 'bitter', 'roboto-slab',
    'zilla-slab', 'cormorant-garamond', 'cormorant', 'libre-caslon-text', 'spectral', 'cardo', 'old-standard-tt',
    'vollkorn', 'alegreya', 'gelasio', 'domine', 'frank-ruhl-libre', 'prata', 'dm-serif-display', 'dm-serif-text',
    'ibm-plex-serif', 'literata', 'newsreader', 'fraunces', 'young-serif', 'instrument-serif', 'bodoni-moda',
    'gilda-display', 'marcellus', 'cinzel', 'cinzel-decorative', 'arvo', 'rokkitt', 'josefin-slab', 'noticia-text',
    'neuton', 'faustina', 'petrona', 'brygada-1918', 'besley', 'yrsa', 'adamina', 'unna', 'sorts-mill-goudy',
    'coustard', 'abhaya-libre', 'castoro', 'kurale', 'gentium-book-plus', 'gentium-plus', 'lusitana', 'mate',
    'tinos', 'bree-serif', 'patua-one', 'slabo-27px', 'rozha-one', 'eczar', 'amiri', 'cormorant-infant',
    # --- Display ---
    'bebas-neue', 'abril-fatface', 'alfa-slab-one', 'righteous', 'lobster', 'lobster-two', 'fredoka', 'bangers', 'anton',
    'archivo-black', 'black-ops-one', 'bungee', 'bungee-shade', 'bungee-inline', 'monoton', 'shrikhand', 'titan-one',
    'luckiest-guy', 'chewy', 'bowlby-one-sc', 'passion-one', 'russo-one', 'staatliches', 'teko', 'fjalla-one',
    'yeseva-one', 'poiret-one', 'baloo-2', 'rammetto-one', 'special-elite', 'press-start-2p', 'vt323', 'creepster',
    'lilita-one', 'paytone-one', 'changa-one', 'carter-one', 'concert-one', 'coiny', 'boogaloo', 'ranchers',
    'rubik-mono-one', 'syne', 'unbounded', 'dela-gothic-one', 'big-shoulders-display', 'league-gothic', 'six-caps',
    'gravitas-one', 'holtwood-one-sc', 'bevan', 'chango', 'ultra', 'oleo-script', 'squada-one', 'audiowide',
    'orbitron', 'bungee-outline', 'londrina-solid', 'mochiy-pop-one', 'rubik-bubbles', 'rubik-doodle-shadow',
    # --- Handschrift ---
    'caveat', 'caveat-brush', 'dancing-script', 'pacifico', 'indie-flower', 'patrick-hand', 'patrick-hand-sc', 'kalam',
    'shadows-into-light', 'shadows-into-light-two', 'gloria-hallelujah', 'playpen-sans', 'architects-daughter',
    'permanent-marker', 'amatic-sc', 'satisfy', 'great-vibes', 'sacramento', 'allura', 'parisienne', 'tangerine',
    'alex-brush', 'kaushan-script', 'courgette', 'cookie', 'yellowtail', 'handlee', 'nanum-pen-script', 'reenie-beanie',
    'rock-salt', 'covered-by-your-grace', 'coming-soon', 'sue-ellen-francisco', 'gochi-hand', 'neucha', 'marck-script',
    'nothing-you-could-do', 'homemade-apple', 'la-belle-aurore', 'mansalva', 'itim', 'mali', 'sriracha',
    'shantell-sans', 'delius', 'delius-swash-caps', 'just-another-hand', 'walter-turncoat', 'cedarville-cursive',
    'zeyada', 'waiting-for-the-sunrise', 'gaegu', 'nanum-brush-script', 'annie-use-your-telescope',
    'loved-by-the-king', 'swanky-and-moo-moo', 'crafty-girls', 'fuzzy-bubbles', 'grape-nuts', 'mynerve',
    'borel', 'pangolin', 'chilanka', 'klee-one', 'nerko-one', 'srisakdi', 'calligraffitti', 'just-me-again-down-here',
    # --- Monospace ---
    'roboto-mono', 'source-code-pro', 'jetbrains-mono', 'courier-prime', 'ibm-plex-mono', 'fira-code', 'fira-mono',
    'space-mono', 'inconsolata', 'ubuntu-mono', 'pt-mono', 'overpass-mono', 'dm-mono', 'red-hat-mono', 'anonymous-pro',
    'cutive-mono', 'oxygen-mono', 'martian-mono', 'victor-mono', 'azeret-mono', 'share-tech-mono', 'b612-mono',
    'nova-mono', 'cousine', 'xanh-mono', 'major-mono-display', 'sometype-mono',
]
FONTS = list(dict.fromkeys(FONTS))   # doppelte Einträge entfernen

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, 'schriften')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(os.path.join(out, 'lizenzen'))

from concurrent.futures import ThreadPoolExecutor

def process(fid, tmp):
    """Holt eine Schrift, wandelt sie um und gibt den Index-Eintrag zurück (oder None)."""
    work = os.path.join(tmp, fid); os.makedirs(work)
    try:
        tgz = subprocess.run(['npm', 'pack', '-q', '@fontsource/' + fid], cwd=work, check=True,
                             capture_output=True, text=True).stdout.strip().splitlines()[-1]
    except subprocess.CalledProcessError:
        return fid, None, 0
    size = 0
    with tarfile.open(os.path.join(work, tgz)) as tf:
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
                variants.append([w, st]); size += len(js)
    if not variants:
        shutil.rmtree(os.path.join(out, fid)); return fid, None, 0
    with open(os.path.join(out, 'lizenzen', fid + '.txt'), 'wb') as f:
        attribution = (meta.get('license') or {}).get('attribution', '')
        f.write(('%s – Lizenz: %s\n%s\n\n' % (meta['family'], (meta.get('license') or {}).get('type', ''), attribution)).encode() + lic)
    return fid, {'id': fid, 'family': meta['family'], 'category': meta.get('category', 'other'),
                 'weights': sorted({v[0] for v in variants}), 'styles': sorted({v[1] for v in variants}),
                 'variants': ['%s-%s' % (w, s) for w, s in variants]}, size

index, total, skipped = [], 0, []
with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(8) as pool:
    for fid, entry, size in pool.map(lambda f: process(f, tmp), FONTS):
        if not entry: skipped.append(fid); continue
        index.append(entry); total += size
        n = len(entry['variants'])
        print('  %-28s %2d %s' % (entry['family'], n, 'Schnitt' if n == 1 else 'Schnitte'), flush=True)
if skipped: print('Nicht gefunden/übersprungen:', ', '.join(skipped))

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
