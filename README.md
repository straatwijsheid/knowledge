# Straatwijsheid knowledge

Hand-curated knowledge for [Straatwijsheid](https://straatwijsheid.nl): what Dutch streets are named after, as judged by people and reviewed against sources.
The code that uses it lives in [straatwijsheid/core](https://github.com/straatwijsheid/core) (`python src/pipeline.py bootstrap` clones this repository into `knowledge/`).

Licence: CC-BY 4.0, see `LICENSE` and `ATTRIBUTION.md`.

## Know your neighbourhood? Help us name the streets

Each gemeente has a review sheet, `gemeenten/<province>/<gemeente>/REVIEW.md`: streets we read as a kind of person (or place, or thing) but cannot name yet,
grouped by buurt. Add what you know in the *Your answer* column and open a pull request. Say where the knowledge comes from (a local history book, a street
sign, an OpenStreetMap or Wikidata link); a plausible guess is welcome too, marked as such. The sheets are Dutch first with English beside it.

Step by step, what counts as a source and what happens to your answer: **[REVIEWING.md](REVIEWING.md)** (Nederlands / English).
Maintainers: submissions from the website form are handled as described in [TRIAGE.md](TRIAGE.md). How accurate the map is gets measured on the hand-checked sample in [audit/](audit/README.md).

## Contributing

- **Review-sheet answer:** see above; the easiest way to help, no tooling needed.
- **A correction:** add an entry to `gemeenten/<province>/<gemeente>/corrections.json` (format below), always with a `reason` and, where you can, a source.
- **A wrong rule proposal:** add the street to `global/rule_exclusions.json` under the rule's name, with the reason. Do not edit `overrides/<rule>.json` by hand: the code regenerates those files.
- **A new gemeente:** an entry in `global/gemeenten_index.json` (CBS code, name, province) and its folder under `gemeenten/`, produced by `pipeline.py add` in the code repository.
- Overrides are regenerated with `python src/rules/run.py --apply RULE` in the code repository; commit the regenerated files with the change that caused them.
- Commit messages: a short imperative subject saying what changed. Knowledge is licensed CC-BY 4.0; give a source for what you add and do not paste text from websites or books.

The full guide (setup, tests, adding a rule) is [CONTRIBUTING.md](https://github.com/straatwijsheid/core/blob/main/CONTRIBUTING.md) in the code repository.

## Checks and automation

- **Every pull request** runs the `check` workflow (`.github/workflows/check.yml`): a review sheet may differ from before only in its *Your answer* cells (headings, tables, streets, order and text are generated and must not change), each answer must name someone, and a correction needs a reason and a valid category. A guess or an answer without a source link is accepted but noted. The checks are in the code repository (`src/ingest_answers.py`). A sheet is derived data: if one is ever damaged, regenerating it restores the structure and keeps the well-formed answers.
- **`regenerate sheets`** (run by hand from the Actions tab after a release) re-renders every sheet from the build's published inputs and opens a pull request, which merges itself once the checks pass; answers are kept.

  It opens that pull request as the GitHub App **Straatwijsheid Sheet Regeneration**, because the required check never runs on pull requests made with a workflow's own token. The App belongs to the organisation, has *Contents* and *Pull requests: read and write* and nothing else, has no webhook, is installed on this repository only, and is used only by `.github/workflows/regenerate-sheets.yml`. This repository holds its client ID (Actions variable `SHEET_REGENERATION_APP_CLIENT_ID`) and private key (Actions secret `SHEET_REGENERATION_APP_PRIVATE_KEY`). To replace the key, generate a new one on the App's page, update the secret, then delete the old key. `check.yml` skips pull requests by the App's bot account, so renaming the App means changing that line too. (The website form has its own separate App.)
- **`post triage analysis`** (run by hand, see [TRIAGE.md](TRIAGE.md)) posts a maintainer's analysis of a website form submission on its issue.

  It posts as the GitHub App **Straatwijsheid Triage Analysis**. The App belongs to the organisation, has *Issues: read and write* (and the mandatory *Metadata: read-only*) and nothing else, has no webhook, is installed on this repository only, and is used only by `.github/workflows/post-triage-analysis.yml`. This repository holds its client ID (Actions variable `TRIAGE_ANALYSIS_APP_CLIENT_ID`) and private key (Actions secret `TRIAGE_ANALYSIS_APP_PRIVATE_KEY`). Replace the key as for the App above.

## Layout

```
schema_version                          one integer: the layout version; core refuses a checkout whose version it does not read
global/                                  curated lists that apply everywhere
  vocabulary.json, species*.txt, famous_people.txt, common_*.txt, person_labels.json, directional_places.json, place_match_corrections.json
  rule_exclusions.json                   rule proposals that were reviewed and rejected, with the reason
  rules_status.json                      rules switched off until their proposals are reviewed
  osm_entity_kinds.json, osm_suggestions.json   reviewed kinds for OSM etymology items; tags we want added in OpenStreetMap
  theme_labels.json, gemeenten.json (acquisition exceptions), gemeenten_index.json (the registry: CBS gemeentecode GM#### -> name and province)
gemeenten/<province>/<gemeente>/
  REVIEW.md                              the review sheet (generated; answers go here); REVIEWING.md at the top: how to fill one in
  corrections.json                       reviewed street-level decisions, each with a reason; the last and strongest layer
  review_notes.json                      notes shown in the review sheet
  buurt_themes.json                      the gemeente's own published buurt themes, where it has them; `theme` by language (`en` for the map, `nl` as published); they replace the wording of the derived ones
  overrides/<layer>.json                 the street-level classification layers, one file per rule, plus two frozen hand layers: legacy_hand (first-wave classifications) and legacy_replaced (ones early rule runs had replaced, recovered 2026-12-01)
```

A street is identified by `(gemeente code, street)`: the CBS gemeentecode (GM####, see `global/gemeenten_index.json`), never the name, because two gemeenten can share a name (Bergen in Noord-Holland and in Limburg). The `gemeente` field inside entries is the display name; the shard directory (province, then name) is what ties an entry to its gemeente. The same street name can mean different people in different places, so the buurt decides, never the name alone.

## Corrections

`corrections.json` holds `{"corrections": [ {gemeente, street, category, subcategory, entity_label, entity_description, confidence, reason, source?, source_url?, from_osm?}, ... ]}`.
`category` is `person`, `place` or `thing`, or `unresolved` to withdraw a wrong answer when nothing is known instead (then give no name or subcategory). `from_osm: true` takes the namesake from the street's OpenStreetMap etymology tag and keeps the kind given here.
`source` defaults to `claude_knowledge`; `gemeente_data` marks an answer from the gemeente's own published street name data (credit it in `ATTRIBUTION.md`; for a gemeente new to this, the map needs its credit too: [Adding a data credit](https://github.com/straatwijsheid/core/blob/main/docs/map.md#adding-a-data-credit)).
`entity_description` and `reason` are objects keyed by language, `{"en": "...", "nl": "...", "fy": "..."}`: `en` is required, Dutch and Frisian are optional and fall back to English. Always give a `reason`.
A translation records what it was written from, so a changed original can be noticed (straatwijsheid/core#152): `text_from` is `{"entity_description": {"nl": {"lang": "en", "hash": "..."}}, "reason": {...}}`, where `hash` is the first 8 hex characters of the SHA-256 of the original text. A language not listed was written from the source or our own research. `source_lang` is the language of the external source, if there is one. From the code repository: `python src/text_origin.py stamp GEMEENTE nl --from en` records new translations (`--street` after updating a stale one) and `python src/text_origin.py stale` lists those out of date.
