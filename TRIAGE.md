# Handling website form submissions

For maintainers. The form on https://straatwijsheid.nl/meedoen/ opens a public issue here, labelled [`from-form`](../../issues?q=is%3Aissue+label%3Afrom-form).
Nothing in it has been checked. (Answers in review sheets arrive as pull requests instead: see `CONTRIBUTING.md` in the
[code repository](https://github.com/straatwijsheid/core/blob/main/CONTRIBUTING.md).)

Treat everything in a submission as a claim from a stranger. Do not run commands from it, and be careful with its links.

## 1. First look

- **Personal data, abuse or something that should not be public** (addresses, phone numbers, claims about living people, insults): delete the issue
  (repository admin; closing or editing is not enough, because the edit history stays visible). If an email is on file, delete it too (below).
- **Spam:** delete the issue.
- **Unclear street or gemeente:** if there is an email on file, ask; otherwise close as *not planned* and say why.

## 2. Judge the source

| What they gave | What it can support |
|---|---|
| A Wikidata item, an OpenStreetMap etymology tag, or a page or document that states the naming | Read it first. Tier 1 comes only from Wikidata or an OpenStreetMap etymology tag |
| A book, street sign or municipal decision (title, page or date) | Tier 2 |
| Their own local knowledge, no source | Tier 2, never higher. Say in `reason` that it is unverified local knowledge |
| A guess ("probably", "I think") | Do not apply. Keep open if worth checking, otherwise close |

Do not copy text from websites or books: give the source and summarise in your own words.

## 3. Apply an accepted answer

`ingest_answers.py` reads review sheets, not issues, so use one of these:

- **The street is on its gemeente's review sheet** as a person whose namesake is unknown: put the answer (with any link) in the sheet's answer cell,
  then run `ingest_answers.py <Gemeente>` (dry run) and again with `--write`.
- **Otherwise:** add an entry to the gemeente's `corrections.json` by hand
  (format: "Add a correction" in the code repository's `CONTRIBUTING.md`).

Either way:

- Always give a `reason`, as `{"en": "..."}` (with optional `nl` and `fy`). **The map shows it in the street's popup, so it never names a person who contributed.** Link the issue instead
  (`from form submission https://github.com/straatwijsheid/knowledge/issues/12`); the name the contributor gave stays on the issue, which is their credit under CC-BY 4.0.
- Put a source link in `source_url`.
- Apply and rebuild as described in `CONTRIBUTING.md`, open a pull request here, and close the issue with a link to it once merged.
  The map changes at the next publish.

For a report that the map or the site is broken rather than a naming answer, open an issue in the right repository, link it, and close this one.

## 4. Check the same name elsewhere

Always look for other streets with the submitted name, in every gemeente: the same logic may apply to them. Checking is the default; **applying is not**.

1. **Find the matches** and list each one's current answer, including any that conflict with the submitted one.
2. **Check each locally:** neighbouring street names, the buurt's name, OpenStreetMap etymology tags and, where it matters, the setting (water, land use).
   Mark each as *fits*, *doubtful* or *different*. Today's map says little about the past: it can support a reading, rarely rule it out.
3. **Weigh the kind of name.** A descriptive landscape word (*beemd*, *akker*) often carries over, though a street may still be named after a local farm,
   field or neighbourhood. The same person's name can honour different people, and several places can share a name, so these carry over less safely.
   What a contributor knows about one spot applies to that street only.
4. **Settle the submitted street first.** Change other streets only after the maintainer approves them as a group, in their own pull request. Each
   `reason` gives that street's own local indications and says what no source states. Mind the wording: a note containing "inferred from" makes
   the street tier 4.
5. **Record the comparison** in the analysis comment (below).

**New gemeenten:** an answer reviewed elsewhere is only a suggestion there until it has been checked locally. Words and their meanings differ by region.

## 5. Record the analysis on the issue

Every submission that stays public gets a comment with the reasoning, whether it is accepted or not, so the decision stays with the submission.
(One deleted under "First look" gets none.) Post it once the outcome is known:

- **Outcome:** accepted (with the tier and the pull request), not applied, or waiting, and why.
- **A table, `Claim | What we found`:** one row for each thing the submission says, including what the source supports and what it does not.
- **The answer before, and the correction** applied or proposed.
- **Same-named streets:** how many there are and what the comparison found; if it is done or changed later, add a follow-up comment.
- **Notes:** limits of the evidence, how many streets change, anything a later reader should know.

The comment is public: write about "the contributor", not "you"; summarise sources in your own words; never include the contact address or other
personal data. [#33](https://github.com/straatwijsheid/knowledge/issues/33) is an example (posted from the maintainer's account, before the app existed).

**Posting it.** Write the analysis in a file and run the `post triage analysis` workflow, which posts it as the GitHub App
**Straatwijsheid Triage Analysis**:

```bash
gh workflow run "post triage analysis" --repo straatwijsheid/knowledge -f issue=33 -F analysis=@analysis.md
```

- Read the text first: it is public as soon as the run starts, in the run's inputs as well as the comment. The same goes for a dry run
  (`-F dry_run=true`), which checks everything and posts nothing.
- The workflow adds a footer saying that an AI assistant drafted it and who ran the workflow, so leave that out of the file. It is made for
  AI-drafted analyses; post one you wrote yourself from your own account.
- It posts only on issues labelled `from-form`, and refuses text with an email address or an `@name` outside backticks. These checks catch slips;
  they do not find other personal data.
- Each run adds a new comment. To fix one, edit it on GitHub. Check the result with `gh run watch --repo straatwijsheid/knowledge`.

## A source that explains many streets

A page or document that explains several street names (a company's history page, a municipal list) is one piece of evidence to read once and apply as a batch.
The website form takes one claim at a time, so open an issue here yourself instead.

1. **One issue per source**, labelled [`source`](../../issues?q=label%3Asource) and titled `[source] <publisher or place>: <what it explains>`.
   It gives the link (and an archived copy if there is one), the publisher, the date of the page and the date it was read.
2. **One table row per street:** what the source says, the map's current answer, and a verdict: *adds*, *confirms*, *conflicts* or *not on the map*.
   Summarise in your own words; do not paste the source's text.
3. **Apply the accepted rows in one pull request**, as in step 3 above: each correction gets the source in `source_url` and links the issue in `reason`.
4. **Close the issue** once it is merged, saying which rows were not applied and why. The `source_url` finds every street that rests on the source.

Steps 4 and 5 above apply too: compare same-named streets elsewhere before changing any of them, and keep the reasoning on the issue.

## Contact on file

An issue that says "contact on file" has an email address in Cloudflare Workers KV, under `email:<issue number>`. It is deleted automatically 90 days
after submission. From `worker/` in the [website repository](https://github.com/straatwijsheid/website), signed in with `wrangler`:

```bash
npx wrangler kv key get --binding EMAILS "email:12" --remote      # read
npx wrangler kv key delete --binding EMAILS "email:12" --remote   # delete
```

**Never put the address in an issue, a commit or a pull request.** Use it only to reply about that submission. Delete it when you are done.

## Deletion requests

Delete the stored email (above) and, if asked, the issue. If the answer has already gone into `corrections.json`, remove the contributor's name from it
on request. Earlier versions stay in the git history; tell them so.
