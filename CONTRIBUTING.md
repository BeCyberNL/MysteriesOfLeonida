# Contributing

Thanks for helping. This repo is a notebook, not a vault: it holds what people found and how sure we are about it.

## What goes in

- Findings in your own words: where, what, when, and how to see it.
- Steps to reproduce: time of day, weather, story chapter, which character, what to do in what order.
- Confirmations and debunks, with how you tested.
- Theories, clearly marked **THEORY**.

## What never goes in

- Game files or anything extracted from them: models, textures, sounds, scripts, data tables, decrypted anything.
- Datamined file names, asset names, internal labels or hashes. Describe the thing instead ("a traffic cone on the
  green horse's head").
- Leaks, pre-release material, piracy or cheat links.
- Screenshots or video files committed to the repo. Link your own instead.
- Long quotes of in-game text. A few words to identify something is enough.
- Personal information about other players.

## Adding a finding

1. Check the mystery's file and its open issues: it may be there already.
2. Add it where it fits, with the grade **LEAD**, and say who found it.
3. Give the place as precisely as you can: the area name from the in-game map and a landmark ("Grayson, the abandoned
   shop 90 m west of the tarot house"). A link to the marker on [theleonidasecrets.com](https://theleonidasecrets.com)
   helps.
4. Add the steps and conditions: chapter, time, weather, character, what you did first.
5. Link your own clip or screenshot if you have one.

New mystery? Copy [templates/mystery.md](templates/mystery.md) into `mysteries/` and add it to the README table.

## Adding a theory

A theory joins pieces into a story; it never upgrades a finding. Copy [templates/theory.md](templates/theory.md) into `theories/`, list every piece it rests on with its grade, and say what would prove it and what would break it. Add it to [theories/README.md](theories/README.md). Argue for or against an existing theory in its Discussion table.

## Confirming

Every mystery file ends with a **Confirmations** table. Add one row per check:

| Finding | Result | Who | Date | How (platform, steps, link to your own clip) |
|---|---|---|---|---|
| The cone on the green horse brings the storm | Confirmed | yourname | 2026-11-30 | PS5, chapter 3, shot the cone at 20:50, lightning at 21:15 ([clip](https://example.com)) |

- **Confirmed** means you saw it yourself, at the place given, following the steps given.
- **Not found** is just as useful: say what you tried.
- Two independent *Confirmed* rows move a LEAD to **CONFIRMED**. Change the grade in the same pull request and mention
  both rows.

## Debunking

Write the test so anyone can repeat it: what the claim predicts, what you did, what happened. A claim becomes
**DEBUNKED** when the test is clear and nobody can show it working. Debunked claims stay in the file, struck through
in a *Tested and rejected* list, so nobody spends a night on them again.

## Proven in the game's scripts

A check done by the notebook's maintainers (the Leonida Anomalies Archive), who read the game's own logic to see what
makes a thing happen. It counts on its own: a finding **proven in the game's scripts** is **CONFIRMED**, and a claim is
**DEBUNKED** when the scripts show that its cause or mechanism cannot be the trigger.

- Public text gives the conclusion in plain words ("the strike needs night, a thunderstorm and the statue in view"),
  never the game's internal names, numbers or labels.
- In a mystery file it goes under *World checks* (or *Tested and rejected* for a debunk), marked "Proven in the game's
  scripts (checked by the Leonida Anomalies Archive)".
- Players' Confirmations rows count as before.

## Style

- Plain sentences. Say what is there before saying what it means.
- One claim, one grade. If a sentence mixes a fact and a reading, split it.
- Dates as YYYY-MM-DD.
- Write story details plainly: readers have finished the story, so no spoiler folds.

## License of contributions

By opening a pull request or an issue with a finding, you agree that your text is published under
[CC BY 4.0](LICENSE), like the rest of the repo, and that you may share it. Credit stays with you: name yourself in
the report or the Confirmations row.

## The files under mysteries/

They start from the case files on [theleonidasecrets.com](https://theleonidasecrets.com) and grow with your additions.
Additions made here are carried to the map when they are confirmed, with credit.
