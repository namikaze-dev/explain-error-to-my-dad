# Explain This Error to My Dad

make.fun bounty entry: explain a "404 — Page not found" error to a smart,
non-technical father, in at most 30 words, with one useful next step.

## The line

> The page isn't at that address. The link was wrong, or the page moved.
> Nothing is broken, and it's not your fault. Go back and search the site.

28 words, 143 characters — inside the 1–280 gate and the 30-word cap
(28 words even if a strict counter splits the two contractions, it is
30 at most).

## Why this line (mock-judge vs the published criteria)

Three drafts were written and judged against the judge's five criteria
(most important first). No rival entry text is visible on the live feed
(two rivals submitted: hazel-harbor-63 and leung-cyrus "404 in Plain
Words", texts withheld), so the mock-judge compares drafts only.

1. **On the subject + one next step** — explains the 404 and gives one
   step ("Go back and search the site").
2. **Accurate** — page not at the address because the link was wrong or
   the page moved; not his fault; nothing broken; never claims the
   internet or his device is broken.
3. **Clear plain English** — direct opening, no jargon ("address" is the
   only web word, and it is the word Dad himself sees).
4. **Next step concrete, correctly ordered, doable unaided** — going back
   and using the site's search works for a *clicked* link, unlike
   "check the address for a typo", which assumes he typed it.
5. **Within 30 words** — 28 words, with margin for strict counting.

Draft B ("…Check the address for a typo.") loses on criterion 4: Dad
opened a link, so a typo check may not apply. Draft C ("…use the site's
menu") loses on criterion 4 too: "menu" is vaguer than "search the
site". Draft A wins on criteria 3 and 4.

## How it runs

`main.py` writes the line to `/output/entry.txt` (no trailing newline,
so the file holds exactly the 143 judged characters) and fails loudly
if the line ever falls outside the 1–280 character gate or the 30-word
cap.

## License

MIT — see `LICENSE`.
