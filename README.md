# pd2-cs

Unofficial Czech translation for PAYDAY 2, loaded through SuperBLT.

## Install

1. Install [SuperBLT](https://superblt.znix.xyz/).
2. Open the latest run in the **Actions** tab and download the `pd2-cs` artifact.
3. Extract it into `PAYDAY 2/mods/`, so that `PAYDAY 2/mods/pd2-cs/mod.txt` exists.

## Translating

Strings live in `loc/*.json` as `"string_id": "Czech text"`.
To find IDs, see the [localization guide](https://modworkshop.net/mod/52178).
A new file must also be added to the list in `lua/localization.lua`.

Check before pushing: `python3 tools/validate.py`
