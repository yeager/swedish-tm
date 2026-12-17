# Swedish translation review, December 16, 2026

The table uses the original filenames. See the [project index](projekt/README.md)
or the [file map](projekt/filkarta.tsv) for the consolidated files.

The original selection contained 1,357 English source strings with single-word
Swedish translations from 16 projects. The [December 17 review](GRANSKNING-20261217.md)
superseded 18 translations, leaving 1,339 pairs, including 251 for Veyon and
82 for OctoPrint. The table shows the original counts.

The [source snapshot](https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex)
contains 712 pairs marked `manually-reviewed` in TMX. For the other 645,
the Swedish review decision matched the subsequent readback. The checksum
identifies the source file at that revision. We kept one reference per pair
and project and assigned no automatic consensus scores.

| Original filename without extension | Word pairs |
| --- | ---: |
| `sv-transifex-deepin-album-ord-20261216` | 3 |
| `sv-transifex-deepin-editor-ord-20261216` | 13 |
| `sv-transifex-deepin-log-viewer-ord-20261216` | 4 |
| `sv-transifex-deepin-screen-recorder-ord-20261216` | 18 |
| `sv-transifex-eopkg-review` | 19 |
| `sv-transifex-handbrake-111-ord-20261216` | 14 |
| `sv-transifex-handbrake-120-ord-20261216` | 39 |
| `sv-transifex-mc-review` | 2 |
| `sv-transifex-musescore-ord-20261216` | 258 |
| `sv-transifex-nextcloud-android-news-ord-20261216` | 39 |
| `sv-transifex-octoprint-ord-20261216` | 83 |
| `sv-transifex-owncloud-android-ord-20261216` | 95 |
| `sv-transifex-owncloud-ios-ord-20261216` | 250 |
| `sv-transifex-qbittorrent-review` | 208 |
| `sv-transifex-qgis-ord-20261216` | 44 |
| `sv-transifex-veyon-ord-20261216` | 268 |

We populated three empty review memories for eopkg, Midnight Commander
and qBittorrent. Eight files had no suitable verified pairs at the time.
We restored the closing TMX tag in Stellarium and moved the closing body
tag past the final 300 entries in the shared Transifex memory. These structural
repairs left the segment text unchanged.

## Existing memories

We repaired character encoding in 13,456 Swedish Weblate segments. One also
needed a factual correction. Another 109 local edits fixed wording, placeholders
and closing tags. The `x-local-review` property distinguishes these edits from
earlier platform readbacks. We did not submit the corrections to Weblate.

We followed [Språkrådet’s guidance on triple consonants](https://frageladan.isof.se/faqs/31080)
at compound boundaries. For example, *källistan* has two consecutive l’s.
Codes, tags, date formats and names require separate checks.

We compared all 645 JSON pairs with each project's `current-rows.json` at
the same revision and excluded five superseded MuseScore decisions.
A readback confirms that the platform saved a translation. Formal Transifex
review status requires separate confirmation.
