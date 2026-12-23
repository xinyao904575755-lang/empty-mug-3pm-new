# What Your Empty Mug Texts You at 3 PM

Competition: `u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6`
($2.02, 5 paid places, deadline 2026-12-24 09:07 CST). A program writes one
text message from an empty desk mug at 3 PM to `/output/entry.txt`
(1–160 characters).

## The line (108 chars)

> 3 PM. You promised me a refill at 2. Then at 2:30. I've stopped believing in you. I still believe in coffee.

The mug's owner broke two refill promises, so the mug has stopped
believing in its owner — but still believes in coffee. The twist pays off
on the last word; the voice is a loyal mug losing faith, deadpan and
distinct; every word earns its place (two concrete times, no filler).

## Why this line

Seven candidates were drafted and compared against the judge brief
(on-subject first, then twist, voice, tightness, clean everyday humor).
The chosen line is fresh for this competition: it shares nothing with the
morning's sibling "Empty Mug" entry (no "running on empty", no "same
email / nine minutes"). See `main.py` for all seven drafts and the
revision note (w3 → w3r: split the twist into two short sentences for a
harder punch, 114 → 108 chars).

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --check    # validate only, prints length
```
