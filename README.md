# PAYDAY 2 Czech translation

[![Build](https://github.com/LosKukos/pd2-cs/actions/workflows/build.yml/badge.svg)](https://github.com/LosKukos/pd2-cs/actions/workflows/build.yml)
[![Latest release](https://img.shields.io/github/v/release/LosKukos/pd2-cs)](https://github.com/LosKukos/pd2-cs/releases/latest)

Unofficial Czech translation for PAYDAY 2, loaded through [SuperBLT](https://superblt.znix.xyz/).
Work in progress: untranslated texts simply stay in English.

## Install

1. Install [SuperBLT](https://superblt.znix.xyz/).
2. Download `pd2-cs.zip` from the [latest release](https://github.com/LosKukos/pd2-cs/releases/latest).
3. Extract it into `PAYDAY 2/mods/`, so that `PAYDAY 2/mods/pd2-cs/mod.txt` exists.
4. Start the game.

To update, replace the `pd2-cs` folder. To uninstall, delete it.

## What is translated

| Area | State |
| --- | --- |
| Main menu, settings, system dialogs | mostly done |
| HUD, objectives, loading tips | mostly done |
| Heist briefings, preplanning | partly |
| Skills, perk decks, inventory | partly |
| Item descriptions, achievements, challenges | mostly missing |
| Subtitles | not started |

The text has no diacritics, because the game font cannot show them.
Names of heists, characters, weapons, skills and perks stay in English.

## Found a mistake?

[Open an issue](https://github.com/LosKukos/pd2-cs/issues/new/choose) with a screenshot.

## Repository layout

```
mod.txt                SuperBLT manifest and version
lua/localization.lua   loads the files from loc/
loc/*.json             translations, "string_id": "Czech text"
tools/translate.py     list untranslated strings, merge translations
tools/validate.py      checks run locally and in CI
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and the style rules, and [CHANGELOG.md](CHANGELOG.md) for history.

## Legal

This is a fan project, not affiliated with or endorsed by Starbreeze or Overkill.
PAYDAY 2 and its original texts belong to their owners.
