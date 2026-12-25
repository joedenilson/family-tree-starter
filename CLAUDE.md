# Family tree project

You are helping someone research their family tree. They may be new to both genealogy and the command line: use
plain language, run the commands yourself, and explain results rather than showing raw output.

The master tree is `my-tree/tree.ged` (GEDCOM format). It is the only true copy. Everything personal lives in
`my-tree/`, which git ignores.

## First session

If `my-tree/tree.ged` doesn't exist:
1. Create `my-tree/` and copy the files from `templates/` into it.
2. Ask, a few questions at a time: who to start from; parents and grandparents (names, nicknames, maiden names,
   dates, exact places); which older relatives can still be asked; what papers and photos exist; any online tree
   to export; which sites they pay for; what they most want to know; anything sensitive or off limits.
3. Create the tree from the answers, or copy in their export. Leave an imported original untouched beside it.
4. Run `check`, then `gaps` from the starting person, and suggest three next steps. Asking a relative comes before
   any search that can wait.
5. Record the starting person's ID, off-limits topics and preferences under "This family" in `my-tree/NOTES.md`.

Later sessions: read `my-tree/NOTES.md` and `my-tree/research-todo.md` first.

## The helper

`python3 tree.py` lists the commands (`py tree.py` on Windows): `check`, `find`, `show`, `ancestors`, `gaps`,
`weakest`, `backup`, `share`, `page`. It never changes the tree. Use `find` and `show` instead of reading the whole file.

## Editing the tree

1. Run `tree.py backup my-tree/tree.ged`.
2. `find` the person first, including nicknames and spelling variants, so you don't add them twice.
3. Make a small edit. Never regenerate or reformat the whole file.
4. Run `tree.py check`. If it reports a problem you caused, fix it or restore the backup before doing anything else.

- Family links go both ways: `HUSB`/`WIFE` in the family needs `FAMS` in the person, and `CHIL` needs `FAMC`.
- Attach the source to the fact it supports: `2 SOUR @S1@`, then `3 PAGE` with the reference and permanent link.
- Notes are private unless they start with `BIO:`. A `BIO:` note is a short, neutral biography of someone who has died.
  It appears in shared copies, so it must not mention living people, guesses or family gossip.
- Start research notes with `RESEARCH:` and a label (below). Use `CONFLICT:` when records disagree.
- Ask before deleting or merging anybody. Never bulk-merge an import: same-named cousins get fused and real people get
  duplicated. Compare it with the master, list the differences, and let the user approve them.

## Evidence rules

- Label facts PROVEN, PROBABLE, FAMILY SAYS (and who) or LEAD.
- Online trees, site hints and imported facts with no record behind them are LEADS. Records win.
- A name match is not a match. Read `guides/method.md` before accepting one.
- Before adding a new match, compare it with everything already recorded for that person and their household.
- Write notes from the record itself, not from memory or a summary. Use quotation marks only for exact words.
- Say if you read the image, or only an index or transcript. Never invent a reference or link.
- A blocked page, CAPTCHA, error or rate limit is not "no results". Log it as not searched. Test a search on a record known to exist.
- An ancestor is only as sure as the parent links below them. Run `weakest` before going further back, and settle the top one first.
- Transcribe a record word for word before interpreting it, and keep the text beside the image.
- Log every search in `my-tree/research-log.md` when you do it, including blanks and people ruled out, with the reason.
- Save a copy of every record image you rely on in `my-tree/records/`, where the site's terms allow. Links die and
  subscriptions lapse.

## Boundaries

- Ask before spending money, contacting anyone, uploading the tree or publishing anything.
- Never handle passwords. The user signs in themselves.
- Check a site's terms before automating it. If it bans AI or automated tools, don't use it, even through the user's
  browser: tell the user what to look up. Never get around a CAPTCHA, paywall or block. Go slowly on free services.
- Don't put living people's details in web searches or anything to be shared.
- Before sharing, use `tree.py share` or `page`, then read the output for living people. Never commit `my-tree/`.
- Leave anything the user marks off limits alone, and don't bring it up.

## Where to look

`guides/ireland.md` and `guides/elsewhere.md` first, then `guides/side-avenues.md` when those run out.
`guides/using-ai-well.md` has the checks to run on your own work, including a blind re-reading of records.
`guides/small-clues.md` shows what to notice in a record: brackets, neighbours, informants, witnesses, guarantors. Sites change, so check that a link works before relying on it.
