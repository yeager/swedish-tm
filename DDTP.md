# Debian DDTP Swedish translation memory

English → Swedish TMX exports. These are snapshots of the local DDTP review
workspace, not a claim that every translation is published or human-approved.

| File | Contents |
| --- | --- |
| `sv-ddtp.tmx` | Signed Debian source and Swedish text with matching local semantic comparison and five-tool QA. |
| `sv-ddtp-local.tmx` | Locally reviewed candidates with two recorded passes, live-source checks and five-tool QA. Publication is not asserted. |
| `sv-ddtp-live-advisory.tmx` | Live queue snapshots with matching local model comparisons and five-tool QA. Publication is not asserted. |

Each entry contains a short description or a complete long description.
Exact source/target pairs are deduplicated. Package names are recorded in
`x-ddtp-package`. Conflicting translations remain separate entries. Automated
checks include svlang, hunspell-sv, swedish-tm, l10n-lint and
swedish-foss-terminology. They do not establish independent human review.

## Updating

Run the import scripts from a checkout with the DDTP workspace available.
Use a verified signed release and its matching QA directory. The scripts
read local evidence and do not submit translations to Debian.

```sh
workspace=/path/to/DDTP-workspace
release=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["release_sha256"])' "$workspace/DDTP-signed-qa-status.json")
python3 scripts/import_ddtp_sv.py --qa "$workspace/.ddtp-signed-qa/$release" --checks "$workspace/DDTP-signed-semantic-checks.jsonl" --release "$release"
python3 scripts/import_ddtp_local_sv.py --workspace "$workspace"
python3 scripts/import_ddtp_live_sv.py --database "$workspace/.ddtp-live-semantic.sqlite3"
```

The signed export matches comparisons by package and exact source and target
hashes, even if the comparison was recorded against an earlier release.
Local snapshots can contain candidates superseded later. Rebuild and inspect
the diff before committing. Do not treat the combined files as a current
Debian publication inventory.

## Recorded local comparisons

`sv-ddtp-recorded.tmx` contains the exact source/target pairs backed by
hash-matched batch QA and recorded local assistant, local model or legacy
separate-source comparisons. Each unit records its comparison method.
These records do not establish independent account approval or publication.
The export excludes missing or mismatched evidence.

```sh
python3 scripts/import_ddtp_recorded_sv.py --workspace "$workspace"
```

## Assistant-checked signed descriptions

`sv-ddtp-assistant-checked.tmx` contains signed source and target pairs with recorded assistant source comparisons and five-tool QA. These entries do not assert independent account approval. The automated sync validates the batch and comparison hashes before export.

## Local advisory comparisons

`sv-ddtp-advisory.tmx` contains source-compared drafts with hash-bound five-tool QA. These units do not establish independent approval or publication.

## Local semantic comparisons

`sv-ddtp-local-comparisons.tmx` contains exact signed-source drafts with recorded local semantic comparisons and five-tool QA. Publication and account approval are not asserted.

## Signed ordered reviews

`sv-ddtp-signed-ordered.tmx` contains exact signed Forky text with the documented ordered account chain. It does not assert human attestation or post-publication review.
