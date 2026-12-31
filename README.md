# Swedish translation memories

Use these English–Swedish translation memories to look up previous translations
and compare how projects translate the same source text in different contexts.

## [Find a project](projekt/README.md)

Choose a TMX file for the full project memory, or a PO file for a smaller
selection of reviewed word pairs. In [Ordverk](https://github.com/yeager/ordverk),
open the import menu and select the file as a translation memory.

| Project | Translation memory |
| --- | --- |
| Stellarium | [sv-stellarium.tmx](sv-stellarium.tmx) |
| LMMS | [sv-lmms.tmx](projekt/sv-lmms.tmx) |
| OpenCloud | [sv-opencloud.tmx](projekt/sv-opencloud.tmx) |
| 0 A.D. | [sv-0ad.tmx](projekt/sv-0ad.tmx) |
| Home Assistant | [sv-home-assistant.tmx](projekt/sv-home-assistant.tmx) |

## [Version 1.1.37](https://github.com/yeager/swedish-tm/releases/tag/v1.1.37)

The project layout replaces 596 TMX files with **179 TMX files** and 41 PO
files with **31 PO files**. The [file map](projekt/filkarta.tsv) lists all
previous paths and their replacements. For example, the 84 Stellarium files
now form one memory with 54,361 distinct entries in Ordverk.

- The 15 memories that Ordverk downloads automatically keep their original
  paths in the repository root.
- [projekt/](projekt/) contains the other 164 memories. We added missing
  entries from the [shared Transifex memory](sv-transifex-reviewed.tmx) to
  77 project memories, so the collections overlap.
- [po/](po/) contains 4,352 reviewed word pairs. For CSV and TBX glossaries,
  see [Swedish FOSS Terminology](https://github.com/yeager/swedish-foss-terminology/tree/main/reviewed).

The merge removed duplicate translation units and retained alternative
translations, contexts and plural forms. Where IDs collided, the original ID
is available in `x-original-tuid`. Check the source and context before choosing
between historical translations and later corrections.

## KDE Swedish

[sv-kde.tmx](sv-kde.tmx) contains the Swedish KDE Frameworks 6 trunk GUI and
documentation translations from [KDE localization](https://invent.kde.org/localization/l10n-sv)
at revision `32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2`. It includes 221,567 GUI
and 63,233 documentation translation units. Plural forms are stored separately.
Catalog paths, gettext contexts and plural indices are retained in properties.
Fuzzy units are marked with `x-gettext-fuzzy=true` and need review before use.
Untranslated entries have no Swedish target and are omitted. See
[kde-import-stats.json](kde-import-stats.json) for counts.

To regenerate, install Python's `polib` package and run
`python3 scripts/import_kde_sv.py`. The script downloads the pinned KDE
archives. Earlier KDE memory versions remain in Git history.

## Installation

With the [Debian repository](https://github.com/yeager/debian-repo) enabled,
run `sudo apt update` followed by `sudo apt install swedish-tm`. On Fedora,
enable the [RPM repository](https://github.com/yeager/rpm-repo) and run
`sudo dnf install --refresh swedish-tm`.

Both packages use revision **20261217-2** and install the new layout under
`/usr/share/swedish-tm/`. Update any custom import paths using the file map.
If you previously imported several batches manually, check for overlapping
entries before importing the consolidated memory.

## Review history

The [December 16](GRANSKNING-20261216.md) and [December 17](GRANSKNING-20261217.md)
reviews document the sources of the word pairs and 977 corrections across nine
existing memories. The [0 A.D. update](https://github.com/yeager/swedish-tm/commit/3056318e0d9867e12368d9a64f61ed476329dec8)
covers review rows through 3,300.

For earlier filenames and snapshots, see the
[tree before consolidation](https://github.com/yeager/swedish-tm/tree/4f686f9eab357fbd4494b9c284218e2638cc4f57).
Please add future corrections to the existing project file.

## Debian DDTP

See [DDTP Swedish translation memory](DDTP.md) for exports, review status and update commands.
