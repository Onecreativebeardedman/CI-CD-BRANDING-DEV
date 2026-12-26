# Mitmachen

[English](CONTRIBUTING.md) · **Deutsch**

Danke, dass du beitragen willst. Jede Person ist willkommen. Eine Schritt-für-Schritt-Anleitung ohne Git-Erfahrung steht im [README](README.md#dein-erster-pull-request-schritt-für-schritt-ohne-git-erfahrung).

## Ablauf

1. **Fork** des Repos anlegen (der Web-Editor erledigt das für dich).
2. **Branch** erstellen, z. B. `korrektur/uk-gebuehren` oder `land/nl`.
3. Änderung machen. **Beide Sprachen:** Jede Datei in `docs/` gibt es in `docs/de/` und `docs/en/` mit gleichem Namen. Legst du eine Datei an oder benennst sie um, ergänze das Gegenstück. Kannst du nicht übersetzen, kopiere deinen Text in den anderen Sprachordner und setze den Status `maschinell übersetzt, ungeprüft` oder eröffne ein Issue mit dem Label `needs-translation`.
4. `python3 scripts/kopfzeilen.py stand` ausführen, um die Tabelle Übersetzungsstand nachzuführen (freiwillig; die Prüfung meldet, wenn sie veraltet ist).
5. **Pull Request** gegen `main` öffnen und die Vorlage ausfüllen.
6. Die automatischen Prüfungen (Markdown, Links, Sprachpaare, Kopfzeilen) müssen grün sein. Eine verantwortliche Person prüft und übernimmt.

Kleine Hinweise ohne Pull Request: ein [Issue](https://github.com/Onecreativebeardedman/CI-CD-BRANDING-DEV/issues/new/choose) eröffnen. Fragen: [Discussions](https://github.com/Onecreativebeardedman/CI-CD-BRANDING-DEV/discussions).

## Regeln für Inhalte

- **Jede Tatsachenaussage** in `docs/` bekommt eine Zeile:
  `Quelle: <Titel, URL> | Abgerufen: <Datum> | Status: verifiziert | Agentenbericht | nicht geprüft | offen`
  (englische Dateien: `Source: … | Retrieved: … | Status: verified | agent report | not checked | open`)
- **verifiziert** nur, wenn du die Primärquelle selbst gelesen hast.
- Neue Aussagen in beiden Sprachen in [Quellen und Verifikation](docs/de/11-quellen-und-verifikation/README.md) eintragen.
- Nur **öffentliche, zitierbare Quellen**. Keine langen Zitate: in eigenen Worten zusammenfassen (Urheberrecht).
- Fehlt eine Information, schreibe «unbekannt» oder «offen». Nichts erfinden: keine Quellen, URLs, Versionen oder Zahlen.
- **Keine Rechtsberatung.** Rechtliche Seiten tragen den Hinweis «Keine Rechtsberatung; Stand und Prüfstatus beachten.»
- Empfehlungen und Priorisierungen als **Einschätzung** kennzeichnen.
- Keine Zugangsdaten, Tokens, privaten Daten oder internen Serverdetails.

## Kopfzeile und Übersetzungsstatus

Die erste Zeile jeder Datei in `docs/de/` und `docs/en/` nennt Sprache, Gegenstück, Quellsprache, Übersetzungsstatus und Datum. Erlaubte Status: `Original` · `von Hand übersetzt` · `maschinell übersetzt, ungeprüft`. Kopiere die Kopfzeile aus einer bestehenden Datei. Hast du eine maschinelle Übersetzung geprüft, setze den Status auf `von Hand übersetzt` und das Datum neu.

## Länder-Module

Länderspezifisches Recht steht in `docs/<sprache>/06-recht/laender/<CODE>/` (ISO-3166-Code, Grossbuchstaben). Der Branding-Kern bleibt länderneutral («nationales Markenamt», keine bestimmte Behörde). Halte dich an [So ergänzt du ein Land](docs/de/06-recht/laender/VORLAGE.md): sechs Abschnitte, nur Primärquellen (Gesetze, Behörden, Register), sonst `offen`. Pull Request mit Label `country:<CODE>`.

## Namenskonventionen

- Ordner und Dateien: Kleinbuchstaben, Bindestriche, nummerierte Kapitel (`06-recht`). Dateinamen in beiden Sprachen gleich.
- Länderordner: ISO-Code in Grossbuchstaben (für das Vereinigte Königreich `UK`).
- Vorlagen: Deutsch in `vorlagen/`, Englisch in `templates/`. Nur offene Formate: MD, CSV, JSON, SVG. Keine Programmdateien oder Layout-Vorlagen für bestimmte Software, keine Vorlagen mit unklarer Lizenz.
- Deutsch in Schweizer Rechtschreibung (`ss`, nie Eszett), Englisch britisch (US-Modul: «trademark»).

## Review

Eine verantwortliche Person prüft Quellen, Status, beide Sprachfassungen und die automatischen Prüfungen. Änderungen an Aussagen mit Status «verifiziert» brauchen die Primärquelle im Pull Request.

## Lizenz deiner Beiträge

Mit einem Beitrag stimmst du zu, dass Texte unter CC BY 4.0 und Code sowie Datendateien unter MIT veröffentlicht werden (siehe [README](README.md#lizenz)).
