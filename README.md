# pinterest-shelf

`shelf.json` maps pages on our sites to the Pinterest pin made for them.
The sites read it to choose the picture for their "Save to Pinterest" prompts
and the "Save this for later" box in articles.

Public URL the sites read:
`https://raw.githubusercontent.com/ertiqah/pinterest-shelf/main/shelf.json`

It is written by the daily Pinterest run (`blogger`: `pinterest/daily/scripts/shelf.mjs build`)
and copied here by the runner after each run. Do not edit it by hand.

Every push is checked by `scripts/validate.py` (only the expected fields, pin links on
pinterest.com, pictures on i.pinimg.com). The sites also drop anything that does not pass
the same rules, so a bad file can never put a foreign link or picture on our pages.

Moved here from a personal account on 2026-12-22 (Jenzo ER-393).

Public on purpose: it only holds public page addresses and public pin links.
