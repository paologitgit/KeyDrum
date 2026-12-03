# Textfeld-Editor

Eigenständiges HTML-Werkzeug zum Gestalten von Textfeldern mit freien Schriften
und Export als SVG oder PDF.

**Verwendung:** `textfeld-editor.html` im Browser öffnen (Doppelklick genügt).
Für den Schriftenkatalog ist eine Internetverbindung nötig; eigene Schriften
(TTF/OTF/WOFF) funktionieren auch offline.

- Schriften: Fontsource (alle Google Fonts und weitere Open-Source-Schriften)
- Schriftliste mit Vorschau in der jeweiligen Schrift; mit ↑/↓ blättern, die Schrift wird sofort angewendet
- Pro Textfeld: Schrift, Schnitt, Grösse (pt), Zeilenabstand, Laufweite, Ausrichtung, Farbe, Position, Breite
- Bilder mit Filtern: Graustufen, Duplex, Strich, Dithering, Punkt- und Linienraster (Raster als Vektoren)
- Farbflächen mit Füllung, Kontur, Eckenradius und Deckkraft
- Farbfelder (Projektpalette); verknüpfte Elemente ändern sich mit
- Ebenen (ein-/ausblenden, sperren, umbenennen, Reihenfolge) und gesperrte Elemente
- Sperren (Laufweite) mit Schnellwahl
- Mehrfachauswahl, Ausrichten (an Auswahl, Satzspiegel oder Seite), Verteilen, gleiche Breite
- Export SVG: Text in Kurven oder als editierbarer Text mit eingebetteten Schriften
- Export PDF: durchsuchbarer Text mit eingebetteten Schriften oder Text in Kurven
- Projekte werden automatisch im Browser gesichert und lassen sich als `.json` speichern

**Entwicklung:** Quelltext in `src/editor.html`, Bibliotheken (opentype.js 1.3.4,
jsPDF 2.5.2) in `vendor/`. Mit `./build.sh` wird `textfeld-editor.html` neu erzeugt.
