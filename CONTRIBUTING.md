# Contributing

**English** · [Deutsch](CONTRIBUTING.de.md)

Thank you for wanting to contribute. Everyone is welcome. A step-by-step guide for people without Git experience is in the [README](README.md#your-first-pull-request-step-by-step-no-git-experience-needed).

## Workflow

1. **Fork** the repository (the web editor does this for you).
2. Create a **branch**, e.g. `fix/uk-fees` or `country/nl`.
3. Make your change. **Both languages:** every file in `docs/` exists in `docs/en/` and `docs/de/` with the same name. If you add or rename a file, add its counterpart too. If you cannot translate, copy your text into the other language folder and set the translation status to `maschinell übersetzt, ungeprüft` or open an issue with the label `needs-translation`.
4. Run `python3 scripts/kopfzeilen.py stand` to update the translation status table (optional; the check tells you if it is out of date).
5. Open a **pull request** against `main` and fill in the template.
6. The automatic checks (Markdown, links, language pairs, headers) must pass. A maintainer reviews and merges.

Small hints without a pull request: open an [issue](https://github.com/Onecreativebeardedman/OCBM.WORK-BRANDING/issues/new/choose). Questions: [Discussions](https://github.com/Onecreativebeardedman/OCBM.WORK-BRANDING/discussions).

## Rules for content

- **Every factual statement** in `docs/` gets a line:
  `Source: <title, URL> | Retrieved: <date> | Status: verified | agent report | not checked | open`
  (German files: `Quelle: … | Abgerufen: … | Status: verifiziert | Agentenbericht | nicht geprüft | offen`)
- **verified** only if you read the primary source yourself.
- Add new statements to [Sources and verification](docs/en/11-quellen-und-verifikation/README.md) in both languages.
- Only **public, citable sources**. No long quotes: summarise in your own words (copyright).
- If information is missing, write “unknown” or “open”. Never invent sources, URLs, versions or figures.
- **Not legal advice.** Legal pages carry the notice “Not legal advice; check the date and verification status.”
- Mark recommendations and priorities as **assessment**.
- No credentials, tokens, private data or internal server details.

## Translation header

The first line of every file in `docs/en/` and `docs/de/` names the language, the other language, the source language, the translation status and the date. Allowed statuses: `Original` · `von Hand übersetzt` (human translation) · `maschinell übersetzt, ungeprüft` (machine-translated, unreviewed). Copy the header from an existing file. Reviewed a machine translation? Change the status to `von Hand übersetzt` and the date.

## Country modules

Country-specific law lives in `docs/<language>/06-recht/laender/<CODE>/` (ISO 3166 code, upper case). The branding core stays country-neutral (“national trade mark office”, not a specific authority). Follow [How to add a country](docs/en/06-recht/laender/VORLAGE.md): six sections, primary sources only (laws, authorities, registers), otherwise `open`. Label your pull request `country:<CODE>`.

## Naming conventions

- Folders and files: lower case, hyphens, numbered chapters (`06-recht`). File names are the same in both languages.
- Country folders: ISO code in upper case (`UK` is used for the United Kingdom).
- Templates: German in `vorlagen/`, English in `templates/`. Open formats only: MD, CSV, JSON, SVG. No program files or layout templates for specific software, no templates with unclear licences.
- Swiss spelling in German (`ss`, never the sharp s), British English in English (US module: “trademark”).

## Review

A maintainer checks sources, status labels, both language versions and the automatic checks. Changes to statuses marked “verified” need the primary source in the pull request.

## Licence of your contributions

By contributing you agree that texts are published under CC BY 4.0 and code and data files under MIT (see [README](README.md#licence)).
