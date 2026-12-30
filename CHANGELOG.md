# Änderungsprotokoll / Changelog

Format angelehnt an «Keep a Changelog»; Versionen nach SemVer. / Based on “Keep a Changelog”; SemVer.

## [Unveröffentlicht / Unreleased]

### Geändert / Changed

- Projekt heisst neu «OCBM.WORK-BRANDING», vorher «CI-CD-BRANDING-DEV». GitHub leitet alte Repo-Adressen weiter; die Projektseite hat eine neue Adresse / Project renamed from “CI-CD-BRANDING-DEV”; GitHub redirects old repository links, the project website has a new address

## [0.2.0] – 2026-12-26

### Hinzugefügt / Added

- Zweisprachige Struktur `docs/de/` und `docs/en/` mit gleichen Dateinamen, Kopfzeile je Datei und Tabelle [Übersetzungsstand](docs/uebersetzungsstand.md) / Bilingual structure with headers and translation status table
- Länder-Module CH, EU, DE, UK, IE, US, AT sowie Platzhalter IN und CA mit Vorlage «So ergänzt du ein Land» / Country modules and “How to add a country”
- Glossar Deutsch–Englisch / Glossary; START-HERE nach Rollen / by role
- Englische Vorlagen in `templates/`, Checklisten auch als CSV / English templates, checklists as CSV
- CONTRIBUTING, Verhaltenskodex, SECURITY und Issue-Formulare in beiden Sprachen / in both languages
- Prüfung der Sprachpaare und Kopfzeilen im Workflow / Language pair check in CI
- GitHub-Pages-Konfiguration / GitHub Pages configuration

### Geändert / Changed

- Branding-Kern länderneutral formuliert; Schweizer Recht in das Länder-Modul CH verschoben / Core made country-neutral; Swiss law moved to the CH module
- Englische Texte sind maschinell übersetzt und ungeprüft; Deutsch bleibt vorerst Quellsprache (offener Punkt X-29) / English is machine-translated, unreviewed; German stays source for now
- Link-Prüfung: Hosts mit Bot-Schutz oder Zeitüberschreitungen ausgenommen (siehe `lychee.toml`) / hosts with bot protection or timeouts excluded

## [0.1.0] – 2026-12-26

### Hinzugefügt

- Grundstruktur nach Unternehmensstufen (Enterprise, KMU, Einzelunternehmen, Hobbyfirma, Non-Profit als Platzhalter)
- Rechtsformen Schweiz (Einzelunternehmen, Kollektivgesellschaft, GmbH, AG, Genossenschaft, Verein, Stiftung) mit Primärquellen aus Fedlex; Ausblick Deutschland; Ausland als offen
- Kapitel Recht, Marken Schweiz, Domains, Lizenzen, Handles, Barrierefreiheit, KI und Marke
- Quellen- und Verifikationstabelle mit offenen Punkten
- Vorlagen: Markenhandbuch-Gerüst, Checklisten, Lizenzregister, Claim-Check, Design-Token-Beispiel
- Beteiligung: CONTRIBUTING, Verhaltenskodex, SECURITY, Issue- und PR-Vorlagen, Prüfung von Markdown und Links
