# Textfeld-Editor

Eigenständiges HTML-Werkzeug zum Gestalten von Textfeldern mit freien Schriften
und Export als SVG oder PDF.

**Verwendung:** `textfeld-editor.html` im Browser öffnen (Doppelklick genügt).

**Offline:** Sechs Basisschriften (Andika, Atkinson Hyperlegible, Source Sans 3, Lora, Playfair Display, Caveat) sind in die HTML-Datei eingebaut und funktionieren immer. Liegt zusätzlich der Ordner `schriften/` neben `textfeld-editor.html`, stehen
348 Schriftfamilien ohne Internet zur Verfügung (Lizenzen in `schriften/lizenzen/`).
Mit Internet kommt der vollständige Fontsource-Katalog dazu. Den Ordner erzeugt
`schriften-erstellen.py` (benötigt npm und fontTools); die Auswahl steht oben im Skript.

- Schriften: Fontsource (alle Google Fonts und weitere Open-Source-Schriften)
- Schriftliste mit Vorschau in der jeweiligen Schrift; mit ↑/↓ blättern, die Schrift wird sofort angewendet
- Pro Textfeld: Schrift, Schnitt, Grösse (pt), Zeilenabstand, Laufweite, Ausrichtung, Farbe, Position, Breite
- Bilder mit Filtern: Graustufen, Duplex, Strich, Dithering, Punkt- und Linienraster (Raster als Vektoren)
- Bilder zuschneiden (Knopf «Zuschneiden» oder Doppelklick): Ausschnitt mit Griffen festlegen, Bild im Rahmen verschieben, Zuschnitt jederzeit aufhebbar
- Farbflächen mit Füllung, Kontur, Eckenradius und Deckkraft
- Freier Farbwähler (Farbfläche, Farbton, Hex, RGB, Pipette in Chrome/Edge, zuletzt verwendete Farben)
- Farbpaletten: eigene Paletten anlegen, benennen, im Browser merken; erzeugen aus Farbharmonien (komplementär, analog, Triade, Tetrade, Abstufungen), aus einem Bild oder aus Vorlagen; verknüpfte Elemente ändern sich mit
- Drehen von Text, Bildern und Farbflächen (Drehgriff, Winkel-Eingabe, ±90°), auch in SVG und PDF
- Ebenen (ein-/ausblenden, sperren, umbenennen, Reihenfolge) und gesperrte Elemente
- Sperren (Laufweite) mit Schnellwahl
- Mehrfachauswahl, Ausrichten (an Auswahl, Satzspiegel oder Seite), Verteilen, gleiche Breite
- Griffpunkte: Ecken proportional (bei Text inkl. Schriftgrösse), Seiten nur horizontal bzw. vertikal; Feldhöhe und vertikale Ausrichtung für Text
- Rückgängig / Wiederholen (Strg/Cmd + Z, Strg/Cmd + Umschalt + Z)
- iPad/iPhone: Dialog „In Dateien sichern / Teilen“ statt Download, keine automatische Grossschreibung
- Druckvorschau mit Drucken in exakter Seitengrösse
- Speichern / Speichern unter (Strg/Cmd + S) mit Wahl des Speicherorts; ebenso für PDF und SVG (in Chrome/Edge, sonst Download)
- Export SVG: Text in Kurven oder als editierbarer Text mit eingebetteten Schriften
- Export PDF: durchsuchbarer Text mit eingebetteten Schriften oder Text in Kurven
- Projekte werden zusätzlich automatisch im Browser gesichert

**Entwicklung:** Quelltext in `src/editor.html`, Bibliotheken (opentype.js 1.3.4,
jsPDF 2.5.2) in `vendor/`. Mit `./build.sh` wird `textfeld-editor.html` neu erzeugt.
