# Trainingslog

Ein Trainingstagebuch für das Smartphone: Pro Training werden Übungen, Sätze und Gewichte erfasst. Beim Erfassen sehen Sie jeweils, was Sie beim letzten Mal gemacht haben.

## Funktionen

- **Neues Training:** Datum wählen (vorausgefüllt mit heute) und „Starten“ tippen. Bei heutigen Trainings wird die Startzeit automatisch gesetzt.
- **Trainingsdauer:** Unten im Training „Training beendet“ tippen. Start und Ende lassen sich oben im Training korrigieren; die Dauer erscheint auch in der Trainingsliste. Versehentlich beendet? „Training fortsetzen“ im Training oder auf der Startseite entfernt die Endzeit wieder.
- **Länger nicht gemacht:** Übungen, die in keinem der letzten 5 Trainings (Anzahl unter „Einstellungen“ wählbar: 5, 8, 10 oder 12) vorkamen, erhalten einen roten Balken mit dem Datum der letzten Ausführung. Oben im Training stehen sie zusätzlich als Liste (antippen springt zur Übung). Die Startseite zeigt ebenso viele Trainings als Raster.
- **Übungen:** Die Liste ist zu Beginn mit diesen Übungen gefüllt: Deadlift, Latzug, Sitting Row, Pull-up, Bankdrücken, Bizeps, Schulter seitlich, Rücken, Butterfly reverse.
- **Sätze erfassen:** Gewicht (Komma oder Punkt), Wiederholungen optional, dann „+ Satz“. Das Gewicht vom letzten Satz ist bereits eingetragen.
- **Letztes Training:** Jede Übung zeigt die Sätze aus dem letzten Training, in dem sie vorkam. Mit „Sätze übernehmen“ wird alles auf einmal kopiert.
- **Neue Übungen** lassen sich während des Trainings unten auf der Seite hinzufügen. Dabei wählen Sie, ob die Übung mit **Gewicht** (kg × Wiederholungen) oder mit **Zeit** (Minuten und Sekunden, z. B. Plank) erfasst wird. Bei Zeit-Übungen kann pro Satz zusätzlich ein Gewicht eingetragen werden, z. B. beim Farmers Walk.
- **Übungen verwalten** (Startseite): umbenennen, zwischen Gewicht und Zeit wechseln, Reihenfolge mit ↑/↓ ändern, ausblenden und wieder einblenden. Ausgeblendete Übungen behalten ihren Verlauf.
- **Notiz und Datum** pro Training lassen sich oben im Training bearbeiten. Die Notiz erscheint auch in der Trainingsliste.
- **Bestwerte:** Ein Satz, der schwerer (bei Zeit-Übungen: länger, und zwar mit gleich viel oder mehr Gewicht als bisher) ist als alles bisher Erfasste, wird mit ★ markiert. Ihr bisheriger Bestwert wird angezeigt.
- **Verlauf** (in jeder Übung über „Verlauf ›“): Bestwert, Anzahl Trainings, Diagramm des Höchstgewichts bzw. der längsten Zeit pro Training (Punkt antippen zeigt die Werte) und eine Liste aller Trainings.
- **Ohne Server:** Ohne erreichbare `api.php` arbeitet die App im lokalen Modus (Speicherung im Browser), damit sie sich sofort ausprobieren lässt.

### Weitere Funktionen

- **Ausdauer:** Übungsart „Ausdauer“ mit Distanz (km) und Dauer, z. B. Fahrradfahren und Joggen (beide sind voreingestellt). Die App zeigt das Tempo als Pace (min/km, unter 15 km/h) oder als Geschwindigkeit (km/h). Bestwert = längste Strecke; im Verlauf Diagramme für Distanz und Tempo, in der Statistik die Kilometer pro Woche.
- **Pausentimer:** Nach jedem Satz läuft unten eine Pause (Standard 90 s, einstellbar). Am Ende vibriert das Smartphone (Android) und es ertönt ein Ton.
- **Fortschrittsvorschlag:** Hatte beim letzten Mal ein Satz mehr als 14 Wiederholungen, schlägt die App das Gewicht dieses Satzes plus die eingestellte Steigerung vor (Standard +2,5 kg) und trägt es gleich ein. Übungen, die unter „Übungen“ als **Rücken** markiert sind, erhalten nur die halbe Steigerung. Vormarkiert (nach Namen): Deadlift, Latzug, Sitting Row, Pull-up, Rücken, Butterfly reverse.
- **Unterstützte Übungen:** Bei Übungen wie Supported Pull-ups bedeutet weniger Gewicht mehr Kraft. Mit **Unterstützt** unter „Übungen“ wird das Gewicht als Unterstützung erfasst: Bestwert ist die geringste Unterstützung, der Vorschlag verringert die Unterstützung um die Steigerung, und die Sätze zählen nicht zum Volumen (kg × Wdh.). Namen mit „support“, „assist“ oder „unterstütz“ werden automatisch markiert.
- **Trainingspläne:** Unter „Pläne“ Übungsauswahlen anlegen (z. B. „Tag A“). Beim Start wählen; im Training lassen sich alle Übungen einblenden.
- **Umfang & Entwicklung:** Zeitraum (3 Monate pro Woche, 12 Monate pro Monat, gesamt pro Monat/Quartal) und Kennzahl (Sätze, Volumen, Zeit, Ausdauer-km, Trainings) wählbar. Säulen mit gleitendem Durchschnitt, Vergleich der letzten 4 Wochen, 3 Monate und des laufenden Jahres mit dem Zeitraum davor (erst, wenn dieser vollständig erfasst ist), Tabelle „Letzte 4 Wochen“ (Woche für Woche mit Veränderung zur Vorwoche, dazu die Übungen pro Woche), Tabelle pro Übung (3 Monate gegenüber den 3 Monaten davor) und ein Jahreskalender.
- **Reserve pro Satz:** Bei Gewichtsübungen optional 0–5+ antippen – wie viele Wiederholungen noch möglich gewesen wären. Erscheint als „R2“ beim Satz, im Export und in der KI-Auswertung. Der Steigerungsvorschlag berücksichtigt sie: ab 8 Wdh. mit 3 oder mehr in Reserve wird gesteigert, ein Satz mit Reserve 0 (am Limit) löst keinen Vorschlag aus.
- **Schwachstellen:** Unter „Einstellungen“ frei anlegbar (z. B. Ellbogen). Im Training unter „Nach dem Training“ je eine Skala 0 (starke Beschwerden) bis 10 (beschwerdefrei). Die Statistik zeigt den Verlauf und – ab 5 Werten – den Vergleich je Übung.
- **Fortschritt:** fünf Ansichten, die gewählte bleibt gespeichert.
  - *Kraft:* jede Übung mit Verlaufslinie, Wert im ersten Training → bester Wert der letzten 3 Trainings und Veränderung; bei Gewichtsübungen zusätzlich das geschätzte Maximum (1 Wdh., Epley-Formel aus Sätzen bis 12 Wdh.).
  - *Ziel:* Zielwert je Übung (z. B. 8 Pull-ups am Stück; gespeichert auf dem Gerät) mit Fortschrittsbalken, Verlauf mit Ziellinie, Wiederholungen pro Training und – falls vorhanden – Verlauf der unterstützten Variante.
  - *Körper:* Körperkarte vorne/hinten, eingefärbt nach Sätzen pro Muskelgruppe (2 Wochen bis 3 Monate); Hauptmuskeln zählen ganz, mitarbeitende anteilig.
  - *Rücken:* Sätze bzw. Volumen der Übungen mit Rückenbelastung als Säulen, Rückenbefinden als Linie, Vergleich von Trainings mit mehr und weniger Rückenlast.
  - *Rekorde:* Zeitleiste aller Bestwerte (neues Höchstgewicht, mehr Wiederholungen mit gleichem Gewicht, weniger Unterstützung, länger, weiter).
- **Verlauf einer Übung:** zusätzlich Diagramm „Geschätztes Maximum“ für Gewichtsübungen.
- **Balance (Seite „Umfang“):** Kraftsätze nach Körperbereich (Oberkörper ziehen/drücken, Schulter/Arme, Beine & Hüfte, Rumpf & Entlastung), Verhältnis Ziehen : Drücken, Bewegungsmuster im Detail und zurückhaltende Hinweise (ab 20 Sätzen im Zeitraum). Den Bereich jeder Übung schlägt die App nach dem Namen vor; unter „Übungen“ änderbar.
- **Rückenbefinden:** pro Training 0 (starke Beschwerden) bis 10 (beschwerdefrei) unter „Nach dem Training“. Die Statistik zeigt den Verlauf und – ab 5 bewerteten Trainings – das Rückenbefinden je Übung im Vergleich zum Durchschnitt, dazu die letzten Notizen.
- **Statistik:** Trainings, Trainingszeit und Volumen pro Woche (12 Wochen), Tagesform pro Training und nach Wochentag, Körpergewicht.
- **Tagesform und Körpergewicht:** unter „Nach dem Training“.
- **Export:** Unter „Einstellungen“ als CSV (Semikolon, für Excel/Numbers).
- **Offline-Modus:** Alle Eingaben werden zuerst auf dem Gerät gespeichert und übertragen, sobald der Server erreichbar ist. Ein schwarzer Balken oben zeigt an, wie viele Einträge noch warten. `sw.js` hält die App-Dateien bereit, damit sich die App auch ohne Netz öffnen lässt (nur über HTTPS).

## KI-Auswertung (optional)

Auf der Startseite unter **„Auswertung mit Claude“** (bzw. „mit KI“ bei einem anderen Modell) wählen Sie einen Zeitraum (4 Wochen, 3 Monate, 12 Monate) und stellen auf Wunsch eine Frage. Die App schickt die Trainingsdaten dieses Zeitraums (Übungen, Sätze, Dauer, Tagesform, Rückenbefinden, Körpergewicht, Notizen) über `api.php` an das KI-Modell und zeigt eine gegliederte Auswertung: Kurzfazit, was gut läuft, Balance, Rücken, Belastung und Erholung, Vorschläge. Die letzte Auswertung bleibt auf dem Gerät gespeichert.

Es gibt zwei Wege. Ist ein OpenRouter-Schlüssel eingetragen, wird OpenRouter verwendet.

**a) Über OpenRouter** (einfacher, viele Modelle zur Auswahl)
1. Auf **openrouter.ai** ein Konto anlegen, unter „Credits“ Guthaben aufladen und unter „Keys“ einen Schlüssel erstellen (beginnt mit `sk-or-`).
2. In `config.php` bei `openrouter_api_key` eintragen. Bei `openrouter_model` die Modell-Kennung genau so eintragen, wie sie auf openrouter.ai/models steht (z. B. `anthropic/claude-opus-5.5`). Es dürfen auch mehrere sein, als Liste `['modell-a', 'modell-b']`: Antwortet das erste nicht (nicht mehr verfügbar, ausgelastet, Limit erreicht), versucht die App das nächste. Das ist besonders bei Gratis-Modellen (Kennung endet auf `:free`) nützlich, die ohne Vorankündigung wegfallen können. Bei Gratis-Modellen müssen Sie in den OpenRouter-Datenschutzeinstellungen meist erlauben, dass der Anbieter Anfragen speichern oder zum Training verwenden darf.
3. `ai_prompt.php` und `ai_openrouter.php` neben `api.php` hochladen. Der Ordner `claude/` wird nicht gebraucht; PHP 7.4 genügt. Der Server braucht ausgehende Verbindungen zu openrouter.ai (cURL oder `allow_url_fopen`).

**b) Direkt bei Anthropic**
1. In der **Claude Console** (platform.claude.com) ein Konto anlegen, unter „Billing“ Guthaben aufladen und unter „API Keys“ einen Schlüssel erstellen. Das ist unabhängig von einem Claude-Abo; abgerechnet wird pro Nutzung (eine Auswertung kostet meist wenige Rappen).
2. Den Schlüssel in `config.php` bei `anthropic_api_key` eintragen (`openrouter_api_key` leer lassen).
3. `ai_prompt.php`, `ai_analysis.php` und den Ordner `claude/` (mit `vendor/`, enthält das offizielle Anthropic-PHP-SDK) neben `api.php` hochladen. Der Ordner ist gross (rund 5000 Dateien); am einfachsten die ZIP-Datei auf den Server laden und dort mit dem Dateimanager des Hosters entpacken. Mit SSH-Zugang geht auch `cd claude && composer install --no-dev`.
4. Voraussetzung: PHP 8.2 oder neuer, ausgehende Verbindungen zu api.anthropic.com.

`check.php` zeigt unter „KI-Auswertung“, ob alles bereit ist. Der API-Schlüssel bleibt auf dem Server; das Smartphone sieht ihn nie. Ohne Schlüssel bleibt die Funktion einfach aus.

## Dateien

| Datei | Zweck |
|---|---|
| `index.html` | Oberfläche (HTML/CSS/JS, Schriften von Google Fonts) |
| `sw.js` | Service Worker für den Offline-Betrieb (neben `index.html` ablegen) |
| `ai_prompt.php` | Anweisungen an das KI-Modell (gemeinsam für beide Wege) |
| `ai_openrouter.php` | KI-Auswertung über OpenRouter (nur mit `openrouter_api_key` aktiv) |
| `ai_analysis.php` | KI-Auswertung direkt mit Claude über das Anthropic-SDK (nur mit `anthropic_api_key` aktiv) |
| `claude/` | `composer.json`/`composer.lock` für das Anthropic-PHP-SDK; `claude/vendor/` liegt der ZIP-Datei bei, nicht im Repository |
| `api.php` | JSON-Schnittstelle zu MySQL (PDO mit vorbereiteten Abfragen) |
| `schema.sql` | Tabellen und Grundübungen |
| `config.sample.php` | Vorlage für die Zugangsdaten → als `config.php` kopieren |
| `migrate.sql` | Nur nötig, falls `api.php` eine bestehende Datenbank nicht selbst erweitern darf |
| `check.php` | Prüfseite für die Einrichtung (zeigt keine Passwörter); kann danach gelöscht werden |

## Datenmodell

```
exercises (id, name UNIQUE, mode 'weight'|'time'|'cardio', back, assisted, area NULL, sort_order, active)
workouts  (id, workout_date, start_time NULL, end_time NULL, note, rpe NULL, back_score NULL, body_weight NULL, plan_id NULL)
plans     (id, name)
plan_exercises (plan_id → plans, exercise_id → exercises)
sets      (id, workout_id → workouts, exercise_id → exercises, set_no, weight_kg NULL, reps NULL, duration_s NULL, distance_km NULL)
```

- Ein Training (`workouts`) hat beliebig viele Sätze (`sets`).
- Jeder Satz gehört zu einer Übung und hat eine Nummer und – je nach Übung – ein Gewicht mit optionalen Wiederholungen oder eine Dauer in Sekunden.
- Bestehende Datenbanken erweitert `api.php` beim ersten Aufruf automatisch (Zeit-Übungen, Start-/Endzeit).
- „Letztes Mal“ = das jüngste frühere Training, das diese Übung enthält. Lässt man eine Übung einmal aus, erscheint trotzdem der letzte tatsächliche Wert.
- Wenn ein Training gelöscht wird, werden seine Sätze mitgelöscht. Übungen werden nie gelöscht, sondern nur deaktiviert (`active = 0`); so bleibt der Verlauf erhalten.

## Installation (Webhosting mit PHP und MySQL)

1. In der Hosting-Verwaltung eine Datenbank und einen Benutzer anlegen.
2. `schema.sql` importieren (phpMyAdmin → Importieren, oder `mysql -u USER -p DB < schema.sql`).
3. `config.sample.php` als `config.php` kopieren, Zugangsdaten und einen eigenen `app_token` eintragen.
4. `index.html`, `sw.js`, `api.php` und `config.php` in denselben Ordner hochladen (unbedingt über HTTPS).
5. Die Seite auf dem Smartphone öffnen, den Zugangscode (`app_token`) einmal eingeben und
   über „Zum Home-Bildschirm“ als App-Symbol ablegen.

Voraussetzungen: PHP 7.4 oder neuer mit `pdo_mysql`, MySQL 5.7+ oder MariaDB 10.3+.

## Fehlersuche

Zuerst `check.php` im Browser öffnen (z. B. `https://ihre-domain/training/check.php`). Die Seite prüft PHP-Version, `config.php`, Zugangscode, Datenbankverbindung, Tabellen und die Weitergabe des Codes und zeigt bei jedem Punkt, was zu tun ist.

- **Login klappt nicht:** Der Code muss genau dem Wert von `app_token` in `config.php` entsprechen (Groß-/Kleinschreibung). Mit „Code anzeigen“ lässt sich die Eingabe kontrollieren. Filtert der Server den Code heraus, weicht die App automatisch auf einen Ersatzweg aus.

- **„Datenbankverbindung fehlgeschlagen“:** Zugangsdaten in `config.php` prüfen (Host, Datenbankname, Benutzer, Passwort). Bei manchen Hostern lautet der Host nicht `localhost`, sondern z. B. `127.0.0.1` oder ein eigener Servername.
- **„Datenbanktabellen fehlen“:** `schema.sql` wurde noch nicht in die Datenbank importiert, die in `config.php` steht.
- **„Datenbankfehler“:** In `config.php` vorübergehend `'debug' => true` setzen. Dann zeigt die App die genaue Meldung der Datenbank. Danach wieder auf `false` stellen.
- Die App zeigt Fehler direkt auf der Seite und wechselt bei Datenbankproblemen nicht in den lokalen Modus. So gehen keine Einträge unbemerkt verloren.

## API

| Aktion | Methode | Daten |
|---|---|---|
| `ping` | GET | – |
| `exercises` | GET | `&all=1` gibt auch ausgeblendete Übungen zurück |
| `exercise_add` | POST | `{name, mode?: "weight"\|"time"}` |
| `exercise_update` | POST | `{id, name?, active?, mode?, back?, assisted?, area?}` |
| `exercise_reorder` | POST | `{ids: [..]}` in gewünschter Reihenfolge |
| `history&exercise_id=` | GET | alle Trainings mit Sätzen dieser Übung |
| `workouts` | GET | – |
| `workout_create` | POST | `{date: "YYYY-MM-DD", start_time?: "HH:MM"}` |
| `workout&id=` | GET | Training mit Sätzen, `previous` (letzte Werte je Übung) und `best` (bisheriger Bestwert je Übung) |
| `workout_update` | POST | `{id, note?, date?, start_time?, end_time?, rpe?, back_score?, body_weight?, plan_id?}` |
| `ai_analysis` | POST | `{data, question?, range}` → `{text}`; braucht `openrouter_api_key` oder `anthropic_api_key` |
| `snapshot` | GET | alle Daten auf einmal (Grundlage für den Offline-Modus) |
| `plan_create` / `plan_update` / `plan_delete` | POST | `{name, exercises}` / `{id, name?, exercises?}` / `{id}` |
| `overview` | GET | letzte 5 Trainings mit ihren Übungen und letztes Datum je Übung |
| `workout_delete` | POST | `{id}` |
| `set_add` | POST | `{workout_id, exercise_id, weight?, reps?, duration?, distance?}` (Gewicht, Dauer in Sekunden und/oder Distanz in km) |
| `set_delete` | POST | `{id}` |

Bei jeder Anfrage wird der Header `X-Token` mitgeschickt (aus `config.php`).

## Ausbauplan

1. **Phase 1 (umgesetzt):** Trainings, Sätze, Gewichte, Anzeige des letzten Trainings, Übungen direkt in der App ergänzen, MySQL-Anbindung, lokaler Modus.
2. **Phase 2 (umgesetzt):** Übungen umbenennen, sortieren und ausblenden; Notiz und Datum pro Training bearbeiten.
3. **Phase 3 (umgesetzt):** Verlauf pro Übung mit Diagramm (Höchstgewicht pro Training) und Markierung neuer Bestwerte.
4. **Phase 4 (umgesetzt):** Offline-Modus mit Abgleich, CSV-Export, Pausentimer, Fortschrittsvorschlag, Pläne, Wochenstatistik, Tagesform, Körpergewicht.
5. **Optional:** Mehrere Personen (Tabelle `users`, Spalte `user_id` in `workouts`) mit richtigem Login statt Token.
