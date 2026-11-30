# Swedish Translation Memory

An English–Swedish translation memory for free and open-source software. Treat every match as a suggestion: verify it against the current source, interface context, terminology and target-project style.

This repository ships TMX translation-memory files. Gettext PO compendia are not included.

## Contents

- Root-level `sv-*.tmx` files are translation-memory exports for several software projects and ecosystems.
- `Home-Assistant/` contains dated Home Assistant Core Lokalise review memories. Use the newest `sv-home-assistant-core-lokalise-verified-canonical-*.tmx`; older dated files are snapshots. `Home-Assistant/source-archive/` contains an older archived snapshot.
- `Music-Assistant/` contains the canonical Lokalise review memory for Music Assistant.

The Home Assistant and Music Assistant memories retain Lokalise identifiers and review provenance. Their status fields distinguish saved and API-read-back translations, reviewed unchanged values and documented source-path follow-ups. Provenance does not replace linguistic review in the destination interface.

## Use TMX suggestions

Import a TMX file into a CAT tool as a translation memory. Review each match before using it. Preserve placeholders, markup, shortcuts, line breaks, plural forms and message context. A context-free match may not fit a string with a different `msgctxt` or interface role.

## Review guidance

1. Confirm that the English source matches the current project version.
2. Read the full source and target in their interface or product context.
3. Check terminology against the project glossary and current Swedish usage.
4. Verify placeholders, markup, punctuation, shortcuts and plural structure.
5. Keep a suggestion only when its meaning and register fit the target project.

Useful Swedish review tools include [svlang](https://github.com/yeager/svlang), [hunspell-sv](https://github.com/yeager/hunspell-sv) and [swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology). Automated findings are prompts for review, not final decisions.
