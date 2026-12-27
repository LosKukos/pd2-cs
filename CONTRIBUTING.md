# Contributing

## Workflow

1. Get the English originals with their IDs:
   `git clone --depth 1 https://github.com/Parapando/Payday-2-UA ../payday-en`
2. See what is missing: `python3 tools/translate.py status`
3. List strings to translate: `python3 tools/translate.py todo menu.csv --prefix menu_pp`
4. Write the translations into a text file, one `index|Czech text` per line, with `\n` for line breaks.
5. Merge them: `python3 tools/translate.py apply batch.txt menu.json`
6. Check: `python3 tools/validate.py`

A new file in `loc/` must also be added to the list in `lua/localization.lua`.

## Releasing

Bump `version` in `mod.txt` and add an entry to `CHANGELOG.md`.
A push to `main` with a new version builds the zip and publishes the release.

## Priority

Menus, inventory and skills first, missions later, VR texts last.
Translate without subagents, they use up the usage limit too fast.

## Style

- No diacritics.
- Informal address ("Stiskni", "Potrebujes").
- Keep placeholders (`$NL;`, `$BTN_INTERACT;`, `##$basic;##`) exactly as in the original.
- Keep button and label texts short, long ones may not fit.
- Heist, job, day and escape titles always stay English (`Jewelry Store`, `Bank Heist: Cash`), including their headline variants (`*_hl`). Plain sentences about a place may be Czech.

## Glossary

| English | In translation |
| --- | --- |
| heist, safehouse, asset | keep (Czech case endings are fine) |
| names of heists, characters, weapons, skills, perks | keep |
| Ammo Bag, Doctor Bag, Sentry Gun and other equipment | keep |
| meth | pernik |
| loot | korist |
| bag (to bag loot) | zabalit |
| secure (loot) | zajistit |
| crew | parta |
| Press / Hold (button prompts) | Stiskni / Drz |
