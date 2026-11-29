# Accuracy check

How often is the map right? Everything else we measure (evidence tiers, agreement with OpenStreetMap on well-known names) cannot answer that
for ordinary streets. This folder holds a **fixed sample** of streets that a person checks by hand. It is the maintainer's measuring stick, not a
call for contributions: to add what you know about a street, use the review sheets or the form (see [REVIEWING.md](../REVIEWING.md)).

| File | |
|---|---|
| [SHEET.md](SHEET.md) | 200 streets from all over the covered area, grouped by gemeente. Instructions at the top |
| [SHEET-eindhoven.md](SHEET-eindhoven.md) | 50 more in Eindhoven, optional, always reported separately |
| `sample.json` | frozen: which streets, and what the map said about each when the sample was drawn. Do not edit |

## Filling it in

Edit a sheet (in GitHub's editor or locally) and type `Y`, `P`, `N` or `?` in **Verdict**. Rows you have not looked at stay empty. It does not
need to be finished to be useful, though the overall figure appears only once every group of streets has at least one judgement.

- **Judge from what you know or can look up**, not from the map: it only repeats the claim, and its popup shows how sure it claims to be. The sheets
  deliberately leave that out.
- Prefer sources that did not feed the answer: a street sign, a local history society, a municipal naming decision, someone who lives there.
  Asking an AI assistant is not an independent check, since many answers started that way.
- Judge the answer as written in the sheet, even if the map has changed since.

## Reading the result

From a checkout of the [code repository](https://github.com/straatwijsheid/straatwijsheid) with a build:

    .venv/bin/python src/audit.py score --list

It reports how often each group is right (with a 95% range), an overall figure that gives each group its true share of streets, and the judged
answers that have changed since the sample was drawn. With 200 streets expect the overall figure to be good to within several percentage
points, and the figure for one group to within 10 to 20 or so: enough to see a large problem or improvement, not a small one.

## Keeping it honest

The sample is not redrawn. If a street in it gets corrected, correct it because it is wrong, as you would any other, and remember that a
correction made only to streets in the sample would raise the score without improving the map.
