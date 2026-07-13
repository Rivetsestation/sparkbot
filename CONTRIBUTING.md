# Contributing to SparkBot

Thanks for helping make SparkBot, the online poker table assistant, better. Bug reports, new player types, translations, docs and code are all welcome.

## What SparkBot is, and the one rule that follows

SparkBot is a free, open-source table assistant for online poker. It works with the tables of the biggest rooms, executing the strategy you configure. Contributions keep it that way:

- No paid tier, no license keys, no feature gates: every feature stays free.
- No telemetry, no cloud storage: bots, runs and credentials stay on the user's disk.
- No support for rooms outside the five listed above without an open discussion first.

Issues and pull requests that ask for any of these are closed. This is not negotiable, and it is the reason the project can be shared openly.

## Before you start
- Search [issues](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/issues) and [Discussions](https://github.com/Rivetsestation/sparkbot-poker-auto-bot/discussions) first.
- For anything bigger than a small fix, open an issue so we can agree on the approach before you write code.

## Reporting a bug
Use the **Bug report** template. The most useful things to include:
- SparkBot version and operating system.
- For anything about a run: the bot's four slider values, hands per session, sessions per run, the rooms and the **random seed**. A run with the same seed and settings should give the same chart; if it does not, that is a bug and we want it.
- For anything at a table: the room, the hand number and what you expected the pot or the stacks to be.

## Development setup
```bash
git clone https://github.com/Rivetsestation/sparkbot-poker-auto-bot
cd sparkbot-poker-auto-bot
# app source lives in /app (Tauri 2 + Rust + TypeScript)
npm install
npm run tauri dev
# engine tests (hand evaluation, pot arithmetic, seeded runs)
cargo test --manifest-path app/src-tauri/Cargo.toml
```

## What a good pull request looks like
- One topic per PR, with a short description and a linked issue.
- Engine and tuning changes come with numbers: the seed, the settings, and the win rates before and after. If a change alters the result of an existing seed, say so in the PR and in the changelog.
- Pot and stack arithmetic must stay exact. Chips never appear or disappear: at every moment the stacks plus the pot equal the starting chips.
- No new network requests beyond the room connections and the update check.
- UI changes follow `design notes`: Apple system fonts named by family with the system stack after them, one flat accent `#d7f24a`, flat fills only, hairlines instead of shadows, no emoji in the interface, plain words before numbers. Re-render the screenshots with `python design/render.py .`
- Update `CHANGELOG.md` under **Unreleased**.

## Proposing a new player type
A player type is a name, a 5×5 pixel face, four slider values and three style words. Open an issue with those, one sentence on how it plays and one on how to beat it (the format of the bestiary in the README). Player types are fixed categories, so changing an existing one changes every saved result: new ones are added, old ones are not edited.

## Translations
UI strings are in `app/src/i18n/<lang>.json`. Copy `en.json`, translate it and open a PR. Keep the poker terms that players use in English (bb/100, heads-up, TAG) and keep the names of the player types consistent with the translated README.

## Code of conduct
Be kind, assume good intent, keep discussions about the work. Harassment of any kind is not tolerated.

By contributing you agree that your contribution is licensed under the MIT License.
