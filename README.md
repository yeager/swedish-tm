# Swedish translation memories

This repository contains English–Swedish translation memories in TMX format.
They provide reviewed examples and suggestions; always verify a match against
its current source, project terminology and interface context.

## Home Assistant Core

The current Lokalise-derived memory is:

`Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx`

It contains entries with provenance for their source key, Lokalise identifiers,
verification method and review status. Older dated TMX files and project
folders are historical snapshots; use the canonical file above for current
reviewed Home Assistant Core entries.

## Music Assistant

`Music-Assistant/sv-music-assistant-lokalise-verified-canonical.tmx` is the
Lokalise-derived Music Assistant memory.

## Use

Import the relevant TMX file in a CAT tool or read it with a TMX-compatible
library. Keep source and target language, project context, placeholders and
formatting in view. A memory entry is not authoritative when the current source
or project conventions differ.
