# Swedish Translation Memory

An English–Swedish translation memory for free and open-source software. The files are intended to help translators find previously used wording. A match is a suggestion, not an approved translation: check it against the current source, interface context, terminology and target-project style.

## Contents

- Root-level `sv-*.po` files are gettext compendia. Matching `sv-*.tmx` exports are provided where available.
- `Home-Assistant/` contains dated Home Assistant Core Lokalise review memories. Use the newest dated `sv-home-assistant-core-lokalise-verified-canonical-*.tmx`; older dated files are snapshots. `Home-Assistant/source-archive/` holds an older archived snapshot.
- `Music-Assistant/` contains the canonical Lokalise review memory for Music Assistant.

The Home Assistant and Music Assistant memories retain Lokalise identifiers and review provenance. Their status fields distinguish saved and API-read-back translations from reviewed unchanged values and documented source-path follow-ups. A provenance status does not replace linguistic review in the destination interface.

## Use a PO compendium

GNU gettext can use one or more PO files as compendia when merging a catalog:

```bash
msgmerge --compendium=sv-gnome.po --compendium=sv-kde.po \
  project.sv.po project.pot -o project.merged.po
```

Review the resulting catalog before using it. Preserve placeholders, markup, shortcuts, line breaks, plural forms and message context. If a PO entry has `msgctxt`, do not rely on a context-free TMX match without checking the original PO or current source.

## Review guidance

1. Confirm that the English source matches the current project version.
2. Read the full source and target in their interface or product context.
3. Check terminology against the project glossary and current Swedish usage.
4. Verify placeholders, markup, punctuation, shortcuts and plural structure.
5. Keep a TM suggestion only when its meaning and register fit the current string.

Useful Swedish review tools include [svlang](https://github.com/yeager/svlang), [hunspell-sv](https://github.com/yeager/hunspell-sv) and [swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology). Automated findings are prompts for review, not final decisions.
