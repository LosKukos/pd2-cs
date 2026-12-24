# pd2-cs

Unofficial Czech translation for PAYDAY 2, loaded through SuperBLT.

## Install

1. Install [SuperBLT](https://superblt.znix.xyz/).
2. Download `pd2-cs.zip` from the latest release.
3. Extract it into `PAYDAY 2/mods/`, so that `PAYDAY 2/mods/pd2-cs/mod.txt` exists.

## Translating

Strings live in `loc/*.json` as `"string_id": "Czech text"`.
To find IDs, see the [localization guide](https://modworkshop.net/mod/52178).
A new file must also be added to the list in `lua/localization.lua`.

Check before pushing: `python3 tools/validate.py`

Do not use diacritics, the game font cannot show them.

English originals with IDs: [Payday-2-UA](https://github.com/Parapando/Payday-2-UA), `Crowdin/source/`.
